# Git & GitHub Engineer

An [MIT-licensed](LICENSE) Agent Skill for inspecting changes, choosing tests, preparing commits and following pull requests through CI. The agent makes the decisions. Local Python helpers check repository state, validate messages and capture test output.

> [!tip]
> Open the extracted **git-github-engineer** folder as an Obsidian vault and start here. No community plugins are required. Regular Markdown links also work on GitHub.

## 📦 Install a verified release

Download both files from [GitHub Releases](https://github.com/alirezaborji/git-github-engineer/releases). Use a POSIX shell with Git, Python 3.10 or newer and PyYAML 6. The GitHub CLI is optional for local work.

1. **Verify and extract** in a fresh directory containing the two downloaded files.

   ```bash
   sha256sum -c git-github-engineer-v1.0.1.zip.sha256
   unzip -n git-github-engineer-v1.0.1.zip
   ```

   ✅ Expect an OK result before extraction. A checksum detects damage. Verify the publisher separately.

2. **Validate** with an isolated Python environment. Activate it in the shell used to launch the agent.

   ```bash
   python3 -m venv ~/.venvs/git-github-engineer
   source ~/.venvs/git-github-engineer/bin/activate
   python3 -m pip install 'PyYAML>=6,<7'
   git-github-engineer/scripts/engine.py validate
   python3 -B -m unittest discover -s git-github-engineer/tests
   ```

3. **Install once** for Codex. This command leaves an existing installation untouched.

   ```bash
   mkdir -p ~/.agents/skills
   test ! -e ~/.agents/skills/git-github-engineer && cp -R git-github-engineer ~/.agents/skills/
   ```

   Start a new session and invoke `$git-github-engineer`. For automatic selection, add this sentence to your active global or project AGENTS.md after preserving existing instructions.

   > Use $git-github-engineer before project changes and at verification and publication checkpoints. Respect local-only requests and explicit approval boundaries.

For a team installation use `.agents/skills/git-github-engineer` under the repository root. For another compatible agent copy the same complete folder to its documented skill directory. Keep the name and executable bits. For upgrades back up the old directory outside discovery roots and validate the fresh copy before replacing it.

## 🧭 Follow a change

For an implementation request such as “Fix duplicate queue entries after a restart,” the agent commits verified changes, pushes the task branch and opens a draft PR or updates the existing PR automatically. It checks the target and outgoing diff before publishing.

> [!warning]
> **Upgrading from v1.0.0** enables all three automatic steps. Say “local only” to prevent remote writes or set [project overrides](references/operations.md). A request for a message alone stays read-only. Merge and release still require approval by default.

```mermaid
flowchart TD
    A[Inspect working tree] --> B{Existing work?}
    B -->|Yes| C[Separate owned changes]
    B -->|No| D[Choose checks]
    C --> D
    D --> E{Checks passed?}
    E -->|No| F[Diagnose within retry limit]
    F --> G[Report or retest]
    E -->|Yes| H[Check message and commit if enabled]
    H --> I{Feature push allowed?}
    I -->|No| J[Stop at requested checkpoint]
    I -->|Yes| K[Push feature branch and manage PR if enabled]
    K --> L[Check CI and reviews at the current SHA]
```

| Task | Open the note |
|---|---|
| Preserve work and pick a base | [Working tree](references/git-workflow.md) · [Branches](references/branch-strategy.md) |
| Plan and explain changes | [Issues](references/github-issues.md) · [Commit messages](references/commit-conventions.md) |
| Check behavior | [Testing](references/testing-strategy.md) · [Review](references/code-review.md) |
| Publish and diagnose | [Pull requests](references/pull-requests.md) · [CI](references/ci-cd.md) |
| Decide whether to ship | [Merging](references/merge-strategy.md) · [Releases](references/release-management.md) |
| Control access | [Security](references/security-rules.md) · [Settings and commands](references/operations.md) |

## ✍️ Check a commit

```bash
S="$HOME/.agents/skills/git-github-engineer"
python3 "$S/scripts/check_message.py" "$S/templates/commit-template.md"
```

A successful check exits silently. A simple change needs only a subject such as `fix(queue): preserve pending entries after restart`. The [message guide](references/commit-conventions.md) defines all seven types. Review the intent and file scope before staging. A request for a suggestion grants no permission to write.

For Git-level enforcement in a trusted repository, inspect `git config --get core.hooksPath` and existing hooks first. If no custom path or commit-msg hook exists, run these commands from that repository. They refuse to overwrite a file.

```bash
hook=$(git rev-parse --git-path hooks/commit-msg)
mkdir -p "$(dirname "$hook")"
test ! -e "$hook" && ln -s "$S/hooks/commit-msg" "$hook"
```

If a hook already exists, integrate the checker into the approved hook chain. The installed hook resolves its own location through symlinks. Keep the skill installed while the hook is linked. For team enforcement use the same checker in trusted CI. A local hook alone cannot enforce remote policy.

## 📤 Export your own version

Share the release ZIP and its checksum together. The installed folder also works for offline transfer after inspection. For a fresh archive from reviewed tagged source, use a dedicated clone.

```bash
git clone https://github.com/alirezaborji/git-github-engineer.git
cd git-github-engineer
python3 scripts/export.py v1.0.1 ../exports
(cd ../exports && sha256sum -c git-github-engineer-v1.0.1.zip.sha256)
```

The exporter reads the local tag. It excludes Git history, uncommitted changes and vault settings. Review every tracked file under the exported directories before creating a new tag. Never put personal configuration or tokens there.

## 🧪 Interview Q&A

**Q1.** Does a clean checkout mean CI passed?

**Q2.** What happens to an untracked file during export?

**Q3.** How do I keep a task local?

> [!answer]- 📋 Answers
>
> **A1.** A clean checkout describes local files. Verify CI separately against the exact PR head.
>
> **A2.** The exporter reads committed files from a tag, so the file stays local.
>
> **A3.** Say “local only” or disable auto_push and auto_pr for the project.

## 🔨 Hands-on practice

1. Run the message checker on the supplied template.
2. Copy the template outside the skill and replace its type with `ci`. The checker should reject it.
3. Run `"$S/scripts/engine.py" inspect` inside a test checkout. Compare the reported branch and files with `git status -sb`.

### 📋 Quick Reference

| Need | Command or file |
|---|---|
| Check the installation | `scripts/engine.py validate` |
| Read the effective settings | `scripts/engine.py policy` |
| Verify a proposed commit | `scripts/check_message.py FILE` |
| Check PR text for attribution | `scripts/check_message.py --pr FILE` |
| Prepare a handoff | [Report template](templates/report.md) |

### 🧠 Things to Remember

The skill runs during agent sessions. It does not monitor your filesystem. A clean tree, passing tests and permission to publish are separate decisions.

### 💡 Pro Tips

Record the tested SHA before pushing. If the remote head changes, repeat the checks for that revision. Keep private test logs outside the repository.

### 🔗 Related Topics

[[operations]] · [[commit-conventions]] · [[security-rules]] · [[release-management]]
