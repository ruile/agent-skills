# Agent skills

Ten independent [Agent Skills](https://agentskills.io/specification) for planning, building and reviewing software. Pick one or use the whole collection. Each folder includes its own instructions, supporting files and license. No shared configuration or global agent instructions are required.

## Start with one skill

Use the [Vercel skills CLI](https://github.com/vercel-labs/skills) to list the collection or install a skill in your current project.

```sh
npx skills add ruile/agent-skills --list
npx skills add ruile/agent-skills --skill h-pr-review
```

Ask your agent to review a working diff for defects, trace the affected callers and identify gaps in the tests. For a user-wide install, add `-g`. For a specific agent, add an option such as `-a claude-code`.

| Skill | When to use it |
| --- | --- |
| [h-shape-work](skills/h-shape-work/SKILL.md) | Agree on the outcome, boundaries and tests before coding. |
| [h-workspace](skills/h-workspace/SKILL.md) | Locate repositories and prepare isolated Git worktrees. |
| [h-issue-authoring](skills/h-issue-authoring/SKILL.md) | Turn a problem into a reproducible issue. |
| [h-pr-authoring](skills/h-pr-authoring/SKILL.md) | Give a reviewer the reason for a change, its shape and test evidence. |
| [h-pr-review](skills/h-pr-review/SKILL.md) | Check a change against its requirements and report actionable defects. |
| [h-diagramming](skills/h-diagramming/SKILL.md) | Explain code or architecture with validated Mermaid diagrams. |
| [h-design-system](skills/h-design-system/SKILL.md) | Build consistent controls, themes and interaction states. |
| [h-stakeholder-design-doc](skills/h-stakeholder-design-doc/SKILL.md) | Compare design options across teams. |
| [h-root-cause-report](skills/h-root-cause-report/SKILL.md) | Separate evidence from inference in an incident report. |
| [h-after-action-reflection](skills/h-after-action-reflection/SKILL.md) | Identify repeatable improvements after an agent session. |

## Edit locally with live links

Use this method if you want your agents to read directly from a checkout. Choose one installation method per skill. Review the checkout first. Local edits and pulled changes become available immediately, including uncommitted edits. Restart the agent if it caches discovery.

```sh
git clone https://github.com/ruile/agent-skills.git
cd agent-skills
./sync
./sync --apply
```

On macOS or Linux with Python 3.10+, `./sync` previews the links. Back up any existing installation before changing ownership. The command links each skill directly to its source in two locations.

| Location | Readers |
| --- | --- |
| `~/.agents/skills` | Codex, Cursor, Gemini CLI and other agents using the shared directory |
| `~/.claude/skills` | Claude Code, respecting `CLAUDE_CONFIG_DIR` |

The command only manages skill links. It leaves instructions, rules and unrelated skills alone. An existing file, directory or different link at a requested destination blocks the entire install. Keep the existing installation, choose different names from the catalogue, or remove the conflict using the original installer.

To manage just one skill, pass its name. You can also pass several names separated by spaces.

```sh
./sync --apply h-workspace
./sync --remove h-workspace
./sync --remove --apply h-workspace
```

Remove links before moving or deleting this checkout. With no names, removal covers all skills currently in the checkout. It removes only symbolic links pointing directly to this checkout's exact absolute skill paths, including any identical links created manually. It leaves directories and changed links in place. If interrupted, inspect the preview and rerun the command.

## Requirements and checks

Most skills are Markdown instructions. They use the tools and permissions available to the agent. Git operations require Git, and hosted operations require access to the relevant service. The optional diagramming skill includes a Python checker that uses `npx` to run a pinned Mermaid CLI and requires a compatible browser. Allow for a package download on first use.

Run the tests with Python's standard library. They check the packages and exercise installation in temporary homes.

```sh
python3 -B -m unittest discover -s tests
```

## License

[MIT](LICENSE). Each skill carries a copy so it can be distributed independently.
