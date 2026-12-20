# Baseline and recovery

## 🧭 Establish ownership

```bash
git status --short --branch
```

Read the first column for staged changes and the second for working-tree changes.

## 📋 Decision guide

Use git status --short --branch, git diff --no-ext-diff --no-textconv and its --cached variant, plus private review of untracked contents. Record staged, unstaged, deleted, renamed, ignored-sensitive and nested changes separately. Inspect relevant nested AGENTS.md files, README, CONTRIBUTING, TESTING, .github and recent history. Inspect lists direct PlatformIO environments only. Use preflight for a clean start. It intentionally refuses dirty trees, active operations and detached HEAD. An unborn branch needs an explicit initial project scope.

For dirty trees preserve the baseline, isolate independent work in a clean worktree using host conventions, or proceed only on clearly separate hunks. Never stage another person's changes. Pause overlapping edits or an unrelated merge, bisect, cherry-pick or rebase. Avoid stash by default. With user direction stash only named owned paths, record the stash object, apply it back carefully and verify before authorized removal.

Inspect remote names, fetch and push destinations privately including URL rewrites, mirrors and extra push URLs. Verify owner, fork, visibility, default branch and upstream. Add or change remotes only for the requested destination. Inspect .gitmodules and git submodule status --recursive. Verify nested cleanliness and pinned SHAs before initialization or update. Review each gitlink change and confirm the child commit is published before its parent.

### 🔗 Related Topics

[[branch-strategy]] · [Guide](../README.md)
