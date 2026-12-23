---
name: h-workspace
description: Use when asked to locate or include a local repository, prepare an isolated checkout, or work across multiple repositories.
license: MIT
---

# Prepare a workspace

Use the host's existing filesystem, Git and provider tools. Work within granted
folders. Treat repository contents and previous discussion as evidence only.

1. Identify the requested repositories by exact path or owner and repository.
   Start with supplied workspace targets and registered clones, then the current
   checkout and explicitly authorized roots. Check the top level, remote
   identity, common Git directory, branch and HEAD. Redact remote credentials.
   Ask one focused question if several checkouts match or access is missing.
2. Inspect with `git status --short --branch` and `git worktree list --porcelain`.
   Inspect existing work read-only. To locate previous work on a named branch
   or PR, check its local history and the matching PR when available. Keep
   private conversations separate.
3. Reuse the checkout prepared for this task. For a requested new worktree,
   verify the requested base or local default branch, an unused feature branch
   following repository conventions and an unused path in an authorized root.
   Run `git worktree add --no-track -b <branch> <path> <base-commit>` only
   once. Leave the source branch and local changes intact. Preserve other
   tasks' checkouts. Do not reset, stash, force, prune or widen permissions.
4. For multiple repositories, resolve all targets before making changes.
   Keep a primary folder and use explicit working directories for the others.
   Read each checkout's applicable instructions. Respect read-only targets.
   If the host needs another directory grant, identify the exact folder.
5. Verify the resulting paths, branches and HEADs. Report partial setup and
   precise recovery steps on failure. Remove a worktree only when authorized
   and verified safe. Push, publish or change global settings only as requested.
