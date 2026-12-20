# Release gate

## 📦 Verify a release

```bash
gh release view v1.0.1 --json tagName,isDraft,assets
```

Compare the tag and asset list with the reviewed release manifest.

## 📋 Decision guide

Confirm release line, version source, changelog, previous tag ancestry and commit range, clean checkout and remote identity. Inspect tag-triggered workflows. Run "$E" release VERSION --remote origin with a proposed new tag. This checks availability only. For a resumed release inspect git tag -v, peeled SHA and existing gh release view instead. Never overwrite an existing tag or asset.

Verify approved SHA, release checks, reviews, provenance, reproducible builds, artifact hashes, signatures, migrations, firmware constraints and rollback. Prepare notes from verified changes. Respect release never. Obtain explicit authorization before publication, deployment and any triggering push. Use project signing policy, push only the intended tag, verify remote SHA and use gh release create with explicit repository, --verify-tag, --notes-file and reviewed assets. Verify published state, hashes, deployment status and health separately. Stop on anomalies and follow authorized rollback procedures.

### 🔗 Related Topics

[[security-rules]] · [Guide](../README.md)
