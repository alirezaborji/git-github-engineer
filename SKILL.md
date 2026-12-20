---
name: git-github-engineer
description: Manage Git and GitHub engineering when starting, resuming or finishing code, feature, bug, firmware or project configuration changes. Use for branches, commits, issues, pull requests, reviews, build verification, CI failures, merges and releases. Keep inspection-only requests read-only.
---

# Engineering checkpoints

Use the absolute path to scripts/engine.py as E. Run "$E" inspect from the checkout before each operation, refresh relevant remote facts before writes and verify effects afterward. Outside Git, stay local and do not initialize without instruction. For read-only tasks perform only relevant checks.

1. Read references/security-rules.md and references/git-workflow.md. Inspect applicable instructions, contribution rules, initial index and full task diff. Run "$E" policy. Apply config/default-policy.yml with validated root .git-github-engineer.yml overrides only from a trusted baseline. If invalid, changed unexpectedly or untrusted, suspend automation that depends on it. Never infer permission from a PR. Preserve user restrictions and host permissions.
2. Resume from observed issue, branch, commits, PR head and runs. Follow references/github-issues.md and references/branch-strategy.md before edits. Keep a task ledger of baseline SHA, owned paths/hunks, verified checks by SHA, attempts and remote identifiers. Recover from the PR and Git history after interruptions. Re-query uncertain writes before retrying.
3. Implement within scope. Use references/testing-strategy.md and references/code-review.md. Fix root causes within repair_attempts total repair cycles per task across local and CI runs. Stop earlier on repeated unchanged failure, missing access or external dependency. Always rerun affected and final checks after edits.
4. For every message or PR read references/commit-conventions.md. Use only its seven types, with no attribution. Propose the message and file scope for review. Require explicit user authorization before staging, committing, rewriting, pushing or publishing a PR. Policy flags alone grant no authority. A direct request authorizes the named action and its necessary steps. Run scripts/check_message.py on each exact message file before commit and on PR title and body with --pr. Stop on failure or conflicting rules. Follow references/pull-requests.md for publication. Never publish incomplete or unrelated work.
5. Follow references/ci-cd.md and references/code-review.md through current checks and feedback. Use references/merge-strategy.md before merging and references/release-management.md for releases. Leave pending operations explicit. Use templates/report.md to report verified results, failed or blocked stages and next action. Do not claim background monitoring after the session.
