# Commit messages

## ✍️ Describe the change

Inspect the full diff, local contribution rules, configured template, signing, hooks and recent history. Split independent purposes. For a message-only request, present the proposed message and file scope and stop. For implementation tasks, commit verified changes automatically when auto_commit is enabled. Never rewrite history without explicit permission.

Use only `type(scope): imperative description` or omit the scope for a repository-wide change. Use lowercase, a short module name and fewer than 72 characters. Prefer one concrete verb. Describe only evidence in the diff. Reject vague catch-ups and unsupported claims about fixes, compatibility or checks.

| Type | Purpose |
|---|---|
| feat | Add functionality or an exercise |
| fix | Correct broken behavior |
| refactor | Reorganize without changing behavior |
| docs | Explain or correct documentation |
| style | Change formatting only |
| build | Change dependencies or build configuration |
| chore | Maintain the repository |

Use a single subject for simple work. For a necessary explanation, add one blank line and a short reason or compatibility consequence. Never add co-author trailers, generated-with lines or assistant or tool credit anywhere in a commit or PR. Check the entire proposed text, including template content. If local rules conflict, report the conflict instead of selecting another format.

```text
fix(queue): preserve pending entries after restart
```

## 🔎 Check the exact message

Run `python3 scripts/check_message.py FILE` from the skill directory. Use `--pr` separately for the PR title and body. Review the verb, accuracy, attribution and scope manually too. The checker catches structural errors and common wording mistakes. See [the guide](../README.md) for hook installation.

With a clean initial index use git --literal-pathspecs add -- PATH for reviewed owned files, or interactive patch selection for mixed changes. Never stage broadly. If unrelated staged work exists use an isolated checkout. Inspect git diff --cached --check, --stat and full staged patch including additions and deletions. Verify staged snapshot independently when unstaged changes affect results. Run required pre-commit checks and secret review. Recheck index immediately before git commit -F PRIVATE_MESSAGE. Keep hooks enabled. Verify parent, hash, signature when required, git show HEAD and remaining status against baseline. Stop unexpected hook edits or empty commits. Use a follow-up commit for corrections.

### 🔗 Related Topics

[[git-workflow]] · [[pull-requests]] · [Guide](../README.md)
