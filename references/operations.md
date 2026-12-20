# Operating the skill

## 🔎 Read local state

Set `E="$HOME/.agents/skills/git-github-engineer/scripts/engine.py"` and run the helper from the target checkout. Review Git configuration, hooks and filters before inspecting unfamiliar projects.

```bash
"$E" inspect
"$E" policy
"$E" preflight
```

The inventory reports paths and status codes without showing remote URLs. A preflight failure on staged work is a reason to separate changes. Never clean another person's working tree to satisfy this check.

## ⚙️ Configure a project

Use [the example](../config/repository-rules.yml) as a starting point for a trusted root `.git-github-engineer.yml`. The helper overlays it on [the defaults](../config/default-policy.yml). Lists replace previous lists. Additional checks never remove required repository gates.

| Key | Meaning |
|---|---|
| auto_commit, auto_push, auto_pr | Enabled by default for implementation tasks. Each controls a separate step. User limits and host permissions take priority. |
| pr_mode | draft or ready, subject to actual readiness |
| issues | never or when_required |
| merge | never, approval or preauthorized. Verify a committed and trusted branch-specific policy independently. |
| release | never or approval |
| required_checks | Exact additional GitHub check names |
| repair_attempts | Zero through five total repair cycles |
| commit_style | strict only. Legacy conventional and repository values resolve to strict. |
| branch_prefix | Fallback prefix when creating an authorized task branch |

For a project that should keep commits local, use this root override.

```yaml
auto_commit: true
auto_push: false
auto_pr: false
```

A one-off “local only” request has the same publication boundary. A request for a proposed message alone never stages files.

## 🧪 Run a reviewed check

```bash
"$E" run -- python3 -m unittest discover -s tests
```

The program runs from the repository root. The helper stores combined output in a private temporary file under /tmp and reports the exit code. Read the actual test counts, remove sensitive logs when finished and report missing prerequisites separately.

## 🌐 Verify remote results

Use `gh auth login --hostname github.com --web` in your terminal if authentication is missing. Never send a token in chat.

```bash
"$E" ci --pr 42 --remote origin
"$E" release v1.2.3 --remote origin
```

Replace the example identifiers. CI exit 0 means returned checks succeeded at local HEAD. Exit 1 means failure or lookup error. Exit 2 means incomplete evidence. Check branch protections separately. The helper recognizes standard github.com remotes. For enterprise hosts use the appropriate host-aware CLI or configured integration.

The release check tests tag availability. It creates no tags and publishes nothing.

### 🔗 Related Topics

[[README]] · [[security-rules]] · [[ci-cd]]
