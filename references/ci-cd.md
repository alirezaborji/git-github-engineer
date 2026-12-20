# Check the current SHA

## 🚦 Locate the failing run

```bash
gh run list --commit "$(git rev-parse HEAD)"
```

Match the run to the event and matrix job before investigating logs.

## 📋 Decision guide

Inspect .github/workflows, reusable workflows, triggers, path filters, permissions, matrix, artifacts and deployment environments. Use "$E" ci --pr N --remote origin for github.com. Exit 0 means all returned checks succeeded at local HEAD, 1 failure or lookup error, 2 incomplete checks. Inspect accompanying output. Confirm completeness independently with gh pr checks N -R OWNER/REPO including --required separately, run lists and paginated API for large sets. Missing, neutral, skipped or stale evidence needs explanation. Poll every 30 seconds for up to ten minutes per cycle unless directed otherwise. Stop on terminal state or access failure.

Match run, attempt, event, head and matrix job with gh run view ID -R OWNER/REPO --json headSha,jobs,conclusion. Capture gh run view ID --log-failed with explicit -R via the private runner. Inspect job logs if needed. Trace earliest actionable failure and reproduce under matching versions. External provider failures require provider evidence. Fix scoped causes, retest, commit and push, then track new runs. For verified transient failures rerun only eligible jobs with gh run rerun ID --failed after checking side effects and retry budget.

When requested or required extend existing coverage first. Choose least permissions, pinned trusted actions, explicit timeouts and appropriate build, lint, unit, integration, firmware size and artifact jobs. Validate YAML and actionlint when available. Gate publication and deployment separately with approved environments, immutable artifacts and rollback plans. Never change secrets or weaken rules to pass.

### 🔗 Related Topics

[[testing-strategy]] · [Guide](../README.md)
