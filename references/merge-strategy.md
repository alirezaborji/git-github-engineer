# Merge gate

## 🔐 Read the merge state

```bash
gh pr view 42 --json headRefOid,mergeable,reviewDecision
```

Replace 42 with the intended PR. A mergeable branch may still lack approval.

## 📋 Decision guide

Read base protection, applicable rulesets, repository allowed merge methods, queue and branch freshness requirements. Check current head SHA, base, draft flag, mergeable, mergeStateStatus, required checks, independent approvals including owners, changes requested and every review thread. Unknown or inaccessible requirements block merge. Ensure no unresolved conversations or conflicts and verify again after any push.

For conflicts inspect git ls-files -u and base, ours and theirs with git show :1:PATH, :2:PATH, :3:PATH where available. Check side identities during rebase. Preserve both intents, consult owners for ambiguous behavior, inspect staged resolution, test combined result and compare against both parents. Continue only the authorized operation.

The never setting blocks every merge. Approval mode needs explicit permission. Preauthorized mode requires independently verified trusted policy explicitly covering this repository and target branch, including protected branches. Respect higher-level restrictions. Use the approved squash, merge, rebase method (rewrites need explicit authority) or required queue with gh pr merge N -R OWNER/REPO --match-head-commit SHA. Never use admin bypass. Verify mergedAt, resulting commit on base and issue state. Queued is pending. Do not delete remote branches automatically.

### 🔗 Related Topics

[[release-management]] · [Guide](../README.md)
