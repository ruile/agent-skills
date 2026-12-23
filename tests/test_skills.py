import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = {p.name for p in SKILLS.iterdir() if p.is_dir()}


class CatalogueTests(unittest.TestCase):
    def test_packages_stand_alone(self):
        self.assertTrue(NAMES)
        for name in NAMES:
            with self.subTest(name=name):
                folder = SKILLS / name
                self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertFalse(folder.is_symlink())
                body = (folder / "SKILL.md").read_text()
                self.assertRegex(body, rf"^---\nname: {name}\ndescription: [^\n]{{1,1024}}\nlicense: MIT\n---\n")
                self.assertEqual((folder / "LICENSE.txt").read_bytes(), (ROOT / "LICENSE").read_bytes())
                for path in folder.rglob("*"):
                    self.assertFalse(path.is_symlink(), path)
                    if path.suffix != ".md":
                        continue
                    content = path.read_text()
                    for other in NAMES - {name}:
                        self.assertNotIn(other, content, path)
                    for link in re.findall(r"\]\(([^)]+)\)", content):
                        if link.startswith(("https://", "#")):
                            continue
                        target = (path.parent / link.split("#")[0]).resolve()
                        self.assertIn(folder, target.parents, link)
                        self.assertTrue(target.is_file(), target)

    def test_incomplete_sequence_declarations_reach_renderer_check(self):
        checker = SKILLS / "h-diagramming/scripts/check-diagrams.py"
        for keyword in ("participant", "actor"):
            with self.subTest(keyword=keyword):
                diagram = f"""```mermaid
---
config:
  look: classic
---
sequenceDiagram
    {keyword}
```"""
                result = subprocess.run([sys.executable, str(checker)], env={"PATH": ""},
                                        input=diagram, capture_output=True, text=True)
                self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
                self.assertIn("parser unavailable", result.stdout)

    def test_diagram_checker_without_renderer(self):
        checker = SKILLS / "h-diagramming/scripts/check-diagrams.py"
        result = subprocess.run([sys.executable, str(checker)], env={"PATH": ""},
                                input="```mermaid\n---\nconfig:\n  look: classic\n---\nflowchart LR\nA --> B\n```\n",
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 3, result.stdout + result.stderr)


class SyncTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.hub = self.home / ".agents/skills"
        self.claude = self.home / ".claude/skills"

    def sync(self, *args, success=True, **env):
        result = subprocess.run([ROOT / "sync", *args], cwd=self.home,
                                env=dict(HOME=str(self.home), PATH=os.environ["PATH"], **env),
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_preview_apply_repeat_and_remove(self):
        self.assertIn("Preview", self.sync())
        self.assertFalse(list(self.home.iterdir()))
        self.sync("--apply")
        for root in (self.hub, self.claude):
            self.assertEqual({p.name for p in root.iterdir()}, NAMES)
            for name in NAMES:
                self.assertTrue((root / name).is_symlink())
                self.assertTrue((root / name / "SKILL.md").samefile(SKILLS / name / "SKILL.md"))
        self.assertIn("Nothing", self.sync("--apply"))
        self.sync("--remove")
        self.assertTrue((self.hub / "h-workspace").exists())
        self.sync("--remove", "--apply")
        self.assertFalse(list(self.hub.iterdir()) + list(self.claude.iterdir()))
        self.assertIn("Nothing", self.sync("--remove", "--apply"))

    def test_provider_collision_blocks_all_links(self):
        self.claude.mkdir(parents=True)
        conflict = self.claude / "h-workspace"
        conflict.symlink_to(self.home / "missing")
        self.sync("--apply", success=False)
        self.assertFalse(self.hub.exists())
        self.assertTrue(conflict.is_symlink())

    def test_preserve_user_files_and_retargeted_links(self):
        self.claude.mkdir(parents=True)
        instructions = self.home / ".claude/CLAUDE.md"
        instructions.write_text("custom")
        self.sync("--apply", "h-workspace")
        item = self.claude / "h-workspace"
        item.unlink()
        item.symlink_to(instructions)
        local = self.hub / "h-pr-review"
        local.mkdir()
        self.sync("--remove", "--apply")
        self.assertTrue(local.is_dir())
        self.assertTrue(item.is_symlink())
        self.assertEqual(instructions.read_text(), "custom")

    def test_custom_claude_directory_and_selection(self):
        custom = self.home / "custom"
        self.sync("--apply", "h-pr-review", CLAUDE_CONFIG_DIR=str(custom))
        self.assertTrue((custom / "skills/h-pr-review/SKILL.md").is_file())
        self.assertFalse(self.claude.exists())
        self.assertEqual(len(list(self.hub.iterdir())), 1)

    def test_shared_alias_and_unsafe_directory(self):
        self.claude.parent.mkdir()
        self.claude.symlink_to(self.hub)
        self.sync("--apply", "h-pr-review")
        self.assertTrue((self.claude / "h-pr-review/SKILL.md").is_file())
        self.sync("--remove", "--apply")
        self.assertTrue(self.claude.is_symlink())
        self.claude.unlink()
        self.claude.symlink_to(self.home / "external")
        self.sync("--apply", success=False)
        self.assertFalse((self.home / "external").exists())
        self.assertFalse(list(self.hub.iterdir()))

    def test_unknown_names_rejected(self):
        self.sync("--apply", "../other", success=False)
        self.assertFalse(list(self.home.iterdir()))
