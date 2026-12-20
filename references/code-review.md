# Review and feedback

## 🔍 Trace a change

```bash
git diff --stat HEAD^ HEAD
```

Start with the affected files and read the full patch before judging impact.

## 📋 Decision guide

Read the base-to-head patch, surrounding callers, tests and migrations. Trace logical edge cases, concurrent interleavings, cancellation, leaks, resource lifetime, permissions, input boundaries, compatibility, error recovery, performance and conventions. Prioritize reproducible findings with path, lines, impact, evidence and a regression test. State residual uncertainty.

Read gh pr view with comments and reviews, inline API comments and paginated GraphQL reviewThreads including isResolved and isOutdated. Reconcile latest reviews with current head. Validate feedback independently, implement valid scoped requests, rerun checks and reference the correcting SHA in authorized responses. Explain disagreements with evidence. Verify resolution, never dismiss blocking feedback or self-approve. Label self-review explicitly.

### 🔗 Related Topics

[[merge-strategy]] · [Guide](../README.md)
