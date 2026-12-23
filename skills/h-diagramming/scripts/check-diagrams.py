#!/usr/bin/env python3
"""Check Mermaid blocks in Markdown against the h-diagramming notation and render them with mermaid-cli."""
import argparse
import html
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

NOTATION = Path(__file__).resolve().parent.parent / "references/notation.md"
CLI = os.environ.get("MERMAID_CLI_PACKAGE", "@mermaid-js/mermaid-cli@12.2.0")
MERMAID_BLOCK = re.compile(r"```mermaid[^\n]*\n(.*?)```", re.DOTALL)
COLOR = re.compile(r"rgba?\([^)]*\)|#[0-9a-fA-F]{3,8}\b")
LABEL_TEXT = re.compile(r"^[A-Za-z0-9 \u2460-\u2473]+$")
FLOW_NODE = re.compile(
    r"[A-Za-z][\w-]*\s*(\[\[|\[\(|\(\[|\(\(|\[/|\[\\|\{\{|\[|\(|\{|>)(.+?)"
    r"(\]\]|\)\]|\]\)|\)\)|/\]|\\\]|\}\}|\]|\)|\})"
)
EDGE_LABEL = re.compile(r"\|([^|]*)\|")
EDGE_TEXT = re.compile(r"(?:--|==|-\.)\s+([^|>]+?)\s+(?:-->|==>|\.->)")
SEQUENCE_ARROW = re.compile(r"(-->>|->>|-->|->|--x|-x|--\)|-\))")
SEQUENCE_BLOCKS = ("loop", "alt", "else", "opt", "par", "and", "critical", "break", "option")
SEQUENCE_SKIPS = ("autonumber", "activate", "deactivate", "end", "rect", "create", "destroy")
FLOW_SKIPS = ("classDef", "class ", "style ", "linkStyle", "click ", "direction", "end")
BROWSER_FAILURE = re.compile(r"Failed to launch the browser|Could not find Chrome|Browser was not found")
STYLE_LINES = ("classDef", "style ", "linkStyle", "box ", "rect ")


def normalize_color(color):
    return color.replace(" ", "").lower()


def color_section(path):
    return path.read_text().split("## Color semantics", 1)[1].split("\n## ", 1)[0]


def code_colors(text):
    return {normalize_color(color) for code in re.findall(r"`([^`]+)`", text)
            for color in COLOR.findall(code)}


def notation_colors(path=NOTATION):
    return code_colors(color_section(path))


def mode_colors(path=NOTATION):
    parts = (part.partition("\n") for part in color_section(path).split("\n### ")[1:])
    return {name.strip(): code_colors(body) for name, _, body in parts}


def mermaid_blocks(text):
    return MERMAID_BLOCK.findall(text or "")


def split_frontmatter(source):
    lines = source.strip("\n").splitlines()
    if lines and lines[0].strip() == "---":
        for index in range(1, len(lines)):
            if lines[index].strip() == "---":
                return "\n".join(lines[1:index]), lines[index + 1:]
    return "", lines


def clean_label(label):
    return label.strip().strip('"').strip()


def labels_after_colon(line):
    return [clean_label(line.split(":", 1)[1])] if ":" in line else []


def flowchart_labels(line):
    if line.startswith("subgraph"):
        rest = line[len("subgraph"):].strip()
        match = re.match(r"[\w-]+\s*\[(.*)\]$", rest)
        return [clean_label(match.group(1) if match else rest)]
    if line.startswith(FLOW_SKIPS):
        return []
    return ([clean_label(match.group(2)) for match in FLOW_NODE.finditer(line)]
            + [clean_label(label) for label in EDGE_LABEL.findall(line)]
            + [clean_label(label) for label in EDGE_TEXT.findall(line)])


def sequence_labels(line):
    first, *rest = line.split(None, 1)
    if first in ("participant", "actor"):
        if not rest:
            return []  # Let Mermaid report the incomplete declaration.
        parts = re.split(r"\s+as\s+", rest[0], maxsplit=1)
        return [clean_label(parts[-1])]
    if first == "box":
        return [clean_label(COLOR.sub("", line[len("box"):]).replace("transparent", ""))]
    if first in SEQUENCE_SKIPS:
        return []
    if first in SEQUENCE_BLOCKS:
        return [clean_label(line[len(first):])]
    if first.lower() == "note" or SEQUENCE_ARROW.search(line):
        return labels_after_colon(line)
    return []


def state_labels(line):
    quoted = re.match(r'state\s+"([^"]*)"', line)
    if quoted:
        return [quoted.group(1)]
    return labels_after_colon(line)


def diagram_labels(body):
    lines = [line.strip() for line in body if line.strip()
             and not line.strip().startswith(("%%", "classDef", "class ", "style ", "linkStyle"))]
    if not lines:
        return []
    extractor = {"flowchart": flowchart_labels, "graph": flowchart_labels,
                 "sequenceDiagram": sequence_labels, "stateDiagram": state_labels,
                 "stateDiagram-v2": state_labels, "erDiagram": labels_after_colon}.get(lines[0].split()[0])
    if extractor is None:
        return []
    return [label for line in lines[1:] for label in extractor(line) if label]


def diagram_issues(source, colors=None, modes=None):
    colors = notation_colors() if colors is None else colors
    modes = mode_colors() if modes is None else modes
    config, body = split_frontmatter(source)
    used = {normalize_color(color) for line in body if line.strip().startswith(STYLE_LINES)
            for color in COLOR.findall(line)}
    change = used & modes["Change mode"]
    issues = []
    if not change and not re.search(r"^config:\s*\n(?:[ \t]+.*\n)*?[ \t]+look:\s*classic\s*$", config, re.MULTILINE):
        issues.append("missing look classic frontmatter")
    if change and used & modes["Explain mode"]:
        issues.append("mixes explain mode blue with change mode colors")
    if re.search(r"\btheme\b", config) or any("theme" in line for line in body if "%%{" in line):
        issues.append("forces a theme")
    for label in diagram_labels(body):
        if not LABEL_TEXT.match(label):
            issues.append(f"label uses characters other than ASCII letters digits spaces and circled numbers: {label}")
    for line in body:
        if line.strip().startswith(STYLE_LINES):
            for color in COLOR.findall(line):
                if normalize_color(color) not in colors:
                    issues.append(f"color not in h-diagramming notation: {color}")
    return issues


class ParserUnavailable(Exception):
    pass


def require_parser():
    if not shutil.which("npx"):
        raise ParserUnavailable("npx is not installed")
    try:
        probe = subprocess.run(["npx", "-y", CLI, "--version"], capture_output=True, timeout=300)
    except subprocess.TimeoutExpired:
        probe = None
    if probe is None or probe.returncode:
        raise ParserUnavailable(f"npx cannot run {CLI}, check access to the npm registry")


def parse_error(output):
    lines = [line.strip() for line in output.strip().splitlines() if line.strip()]
    start = next((index for index, line in enumerate(lines) if "Error" in line), max(len(lines) - 4, 0))
    return " | ".join(lines[start:start + 4])


def svg_text(svg):
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", " ", svg)))


def render_issues(source):
    with tempfile.TemporaryDirectory() as work:
        source_path, svg_path = Path(work, "diagram.mmd"), Path(work, "diagram.svg")
        source_path.write_text(source)
        result = subprocess.run(["npx", "-y", CLI, "-q", "-i", str(source_path), "-o", str(svg_path)],
                                capture_output=True, text=True)
        if result.returncode and BROWSER_FAILURE.search(result.stdout + result.stderr):
            raise ParserUnavailable("mermaid-cli cannot start its browser")
        if result.returncode:
            return [f"Mermaid cannot render it: {parse_error(result.stdout + result.stderr)}"]
        text = svg_text(svg_path.read_text())
    return [f"label lost in rendering: {label}" for label in diagram_labels(split_frontmatter(source)[1])
            if re.sub(r"\s+", "", label) not in text]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", help="Markdown files; standard input when omitted.")
    args = parser.parse_args(argv)
    sources = [(name, Path(name).read_text()) for name in args.files] or [("stdin", sys.stdin.read())]
    blocks = [(name, number, block) for name, text in sources
              for number, block in enumerate(mermaid_blocks(text), 1)]
    if not blocks:
        print("No Mermaid diagrams found.")
        return 1
    unavailable = None
    try:
        require_parser()
    except ParserUnavailable as error:
        unavailable = error
    colors = notation_colors()
    failed = 0
    for name, number, block in blocks:
        issues = diagram_issues(block, colors)
        if unavailable is None:
            try:
                issues += render_issues(block)
            except ParserUnavailable as error:
                unavailable = error
        failed += bool(issues)
        for issue in issues:
            print(f"{name} diagram {number}: {issue}")
    if unavailable is not None:
        print(f"Mermaid parser unavailable: {unavailable}.")
        return 1 if failed else 3
    print(f"{len(blocks) - failed} of {len(blocks)} diagrams follow the notation and render.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
