# Publish and resume

## 📬 Find the existing request

```bash
gh pr list --state all --head "$(git branch --show-current)"
```

Confirm the source owner and target branch before updating a match.

## 📋 Decision guide

Apply [message rules](commit-conventions.md) to the complete title and body before creating or editing. Never add generator credit.

Inspect gh pr list -R OWNER/REPO --state all --head BRANCH and confirm head owner, base, SHA, open state and related issues. Compare git diff BASE...HEAD and all outgoing history. Check remote tip immediately before git push -u REMOTE HEAD:refs/heads/BRANCH to a verified task branch. Stop on divergence or unexpected destination. Confirm with git ls-remote and PR headRefOid.

Read repository PR templates including .github/PULL_REQUEST_TEMPLATE. Write a private body file, using templates/pr-template.md only as fallback. Explain impact, cause, solution, risks and evidence. Use Refs for partial work and closing keywords only for complete intended closure. Recheck for duplicates. Use gh pr create -R OWNER/REPO --base BASE --head BRANCH --title TITLE --body-file FILE --draft (qualify fork head as needed). Omit draft only under ready policy when verified and host permits. For existing PR reread body, preserve human content and use gh pr edit NUMBER with explicit target and changed fields only. Never silently reopen or promote. Verify URL, title, body, base and head. After updates refresh checks and reviews.

### 🔗 Related Topics

[[code-review]] · [Guide](../README.md)
