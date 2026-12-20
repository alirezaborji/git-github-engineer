# Issues

## 🔎 Find related work

```bash
gh issue list --state all --search "reconnect in:title"
```

Check closed issues for regressions before opening another report.

## 📋 Decision guide

Use gh issue list -R OWNER/REPO --state all --search "keywords in:title,body" with alternate component and symptom terms. Inspect candidates with gh issue view NUMBER -R OWNER/REPO --comments and linked PRs. Distinguish reproduction and expected behavior from feature acceptance criteria. Reuse an existing match. Check closed regressions and duplicates.

Only create when requested or required by trusted workflow and issues is when_required. Check issue forms, repeat search immediately before gh issue create with explicit -R, --title and --body-file. Use templates/issue-template.md as fallback. Verify labels and milestones exist, assign only when requested. Preserve existing body and human edits with gh issue edit after rereading. Record authorized progress with evidence and links once per milestone. Close only after verification against acceptance criteria and repository closure rules. Check resulting state.

### 🔗 Related Topics

[[pull-requests]] · [Guide](../README.md)
