# Agent skills

Ten independent skills for planning changes, reviewing code and explaining how a system works. Start with a question like “What could break if we merge this?” and get a review that connects a failure to the code, the people affected and a test that would catch it.

## Quick start

With [Node.js](https://nodejs.org/) (including `npx`) and [Git](https://git-scm.com/) installed, run this once to install all ten skills for Codex and Claude Code across projects. This skips confirmation. If you already use live links for these names, [update your checkout](#live-links) instead.

```sh
npx --yes skills add ruile/agent-skills -g -a codex claude-code -y
```

Use just one agent? Keep only its name after `-a`. Explicit names prevent the CLI from targeting every supported agent if it detects none. Other agents that read the shared skills directory may also discover the skills.

Prefer to try just the review skill? Run the command below. Replace `-g` with `-p` for the current project only.

```sh
npx skills add ruile/agent-skills --skill h-pr-review -g
```

### Try your first review

Try this prompt in a project with local changes.

> Review my uncommitted changes. Which behavior could regress, and what test would catch it? Keep the review in chat.

The agent can pick a skill from its description. To choose it yourself, start the prompt with the skill name.

| Agent | Prompt |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$h-pr-review Review my uncommitted changes.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/h-pr-review Review my uncommitted changes.` |

If the skill is missing, run `npx skills list -g` to check the global installation, then restart the agent. The skills use the tools and permissions your agent already has. Reviewing a local diff requires no GitHub account.

### What a useful review looks like

In this [worked example](skills/h-pr-review/examples/forward-test.md), a change lets teammates download each other's reports. Both the user and the report can have an empty team ID.

**A summary of the change**

> Owners, teammates and administrators can download reports. Tests cover matching and different teams.

**A finding from the same change**

> **Blocking · Unassigned users can read other people's reports.** In `can_download`, the team check passes when both IDs are `None`. A user without a team can download a stranger's unassigned report. Require both team IDs to be non-null before comparing them. Add a regression test with two unrelated users, no team and no admin privileges. The download should be denied.

The review skill also checks for evidence that rules out a suspected bug. See the [clean change example](skills/h-pr-review/examples/forward-test.md#scenario-b-clean-normalization-change) for a case where no finding is warranted.

## Choose a skill

| Skill | Try asking |
| --- | --- |
| [h-shape-work](skills/h-shape-work/SKILL.md) | “Before we code, compare two ways to add offline editing. What should we test?” |
| [h-workspace](skills/h-workspace/SKILL.md) | “Find the API and web repos. Show me which worktrees are already in use.” |
| [h-issue-authoring](skills/h-issue-authoring/SKILL.md) | “Turn these reproduction steps into a GitHub issue draft.” |
| [h-pr-authoring](skills/h-pr-authoring/SKILL.md) | “Draft a PR description that explains the change, rollout risk and test evidence.” |
| [h-pr-review](skills/h-pr-review/SKILL.md) | “Review this branch against main. Trace the callers of the changed API.” |
| [h-diagramming](skills/h-diagramming/SKILL.md) | “Draw the checkout flow and show where a payment can be retried.” |
| [h-design-system](skills/h-design-system/SKILL.md) | “Make these forms share focus, error and disabled states.” |
| [h-stakeholder-design-doc](skills/h-stakeholder-design-doc/SKILL.md) | “Compare the migration options for the teams that need to decide.” |
| [h-root-cause-report](skills/h-root-cause-report/SKILL.md) | “Use these logs to draft an incident timeline. Flag what we still can't explain.” |
| [h-after-action-reflection](skills/h-after-action-reflection/SKILL.md) | “Where did we lose time in this session? Suggest one repeatable improvement.” |

Each [Agent Skill](https://agentskills.io/specification) works on its own. No global instruction file is required. The `h-diagramming` checker uses Python 3.10+, `npx` and a compatible browser to render Mermaid diagrams. Its first run may download Mermaid CLI.

## Update or remove

For the global [Vercel skills CLI](https://github.com/vercel-labs/skills) installation above, use this command to update just this collection.

```sh
npx skills update -g --source ruile/agent-skills
```

Remove one global skill by name. Check the name first. The CLI can skip confirmation inside an agent session.

```sh
npx skills remove h-pr-review -g
```

## Live links

<details>
<summary>Developing skills locally? Link your agents to a checkout.</summary>

On macOS or Linux with Python 3.10+, clone the repo and preview the links. Use one installation method per skill. Back up any local edits before switching methods.

```sh
git clone https://github.com/ruile/agent-skills.git
cd agent-skills
./sync
```

Review the checkout and the preview, then run `./sync --apply` to link all ten. To link a subset, pass the same names to both commands.

```sh
./sync h-workspace
./sync --apply h-workspace
```

| Location | Readers |
| --- | --- |
| `~/.agents/skills` | Codex, Cursor, Gemini CLI and other agents using the shared directory |
| `~/.claude/skills` | Claude Code, respecting `CLAUDE_CONFIG_DIR` |

The script creates direct symlinks and leaves global instructions alone. A conflicting file, directory or link blocks the whole install. Keep the existing installation, select other skills, or remove the conflict using the original installer.

Run `git pull --ff-only` in the checkout to update. Existing links expose edits immediately, including uncommitted changes. Run `./sync` again to preview links for newly added skills. Restart the agent if it caches discovery.

Before moving or deleting the checkout, preview and remove the links. Omit the name on both commands to cover every skill currently in the checkout.

```sh
./sync --remove h-workspace
./sync --remove --apply h-workspace
```

Removal only unlinks exact absolute targets in this checkout, including identical links made manually. It preserves directories and changed links. If interrupted, inspect the preview and rerun the command.

The installation tests use temporary homes. Run the suite with `python3 -B -m unittest discover -s tests`.

</details>

## License

[MIT](LICENSE). Each skill includes its own copy.
