# Select and prove checks

## 🧪 Identify the tested revision

```bash
git rev-parse HEAD
```

Record this hash with the test results and include any uncommitted changes in the report.

## 📋 Decision guide

Map each affected package and dependency to instructions, README, TESTING, docs, Make targets, package.json scripts and lockfile, pyproject tools, CMake presets, platformio.ini, test scripts and Actions matrix including versions, services, exclusions and working directories. Inspect before executing. Match CI tooling. Select regression reproduction, unit, integration, lint, format check, static analysis, dependency and security scans, compilation and packaging as relevant. Include every required_checks entry and repository gate. Map local names to commands and CI names to exact contexts. Stop if a required result is unknown.

Run "$E" run -- PROGRAM ARG ... once per reviewed command from repository root. Use tool directory flags for subpackages. It captures complete stdout and stderr privately under /tmp and preserves exit status. Avoid credentials, inspect logs privately with redaction and remove temporary logs when no longer needed. Check test counts and skip markers even on zero exit. Record first causal diagnostic, distinguish environment failure from regression, fix in scope and repeat. Never loosen assertions, remove tests or disable gates.

For PlatformIO resolve default_envs, extra_configs, extends, flags, scripts, board, partition CSV, framework, dependencies and test filters. Inspect test/ and hardware fixtures. For each affected ENV run pio run -e ENV and pio run -e ENV -t size where supported. Compare actual image bytes including signing overhead with board limits and each OTA slot, filesystem and reserved regions. Preserve update and rollback layout. Run verified native suites separately. Device tests may flash a board. Confirm target and authorization first.

Where present test ESP32-S3 FreeRTOS task ownership, reconnect backoff, MQTT replay, SQLite durability, independent telemetry endpoints, gateway recovery and OTA interruption. Derive applicability from actual code. Report separately per environment and check as passed, failed, skipped, not executed or requires physical hardware. A build proves compilation only.

### 🔗 Related Topics

[[ci-cd]] · [Guide](../README.md)
