# Choose the base

## 🌿 Compare histories

```bash
git log --oneline HEAD..@{upstream}
```

These commits exist upstream but are missing locally. Verify the upstream name first.

## 📋 Decision guide

Read documented flow, branch names, issue keys, release lines and open PRs. Fetch the verified remote and compare git rev-list --left-right --count BASE...HEAD and git log --oneline BASE..HEAD. Reuse the intended task branch after verifying ownership and PR base. Otherwise git switch -c NAME --no-track BASE from a clean verified base. Validate with git check-ref-format --branch and check local and remote collisions. Use branch_prefix plus short task slug when no local convention exists.

Use git pull --ff-only only with a verified upstream and clean state. For divergence review both sides, merge the base when permitted or request explicit rebase authority. Never silently change a stacked PR base. Verify all outgoing commits after sync. See merge-strategy.md for conflicts.

### 🔗 Related Topics

[[git-workflow]] · [Guide](../README.md)
