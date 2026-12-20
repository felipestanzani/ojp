# Multinode matrix scheduling pilot

The pilot is on `ci/optimize-github-actions-execution`, based on `c1cf9233a8f817e12614bc16ce60b31982042f35`. Read-only remote ref checks matched the audit revision on upstream and the fork. The pinned audit and its timing inputs are in the preceding audit commit.

## Change and evidence

In [.github/workflows/main.yml](../../.github/workflows/main.yml), `multinode-test` and `multinode-xa-test` each go from one to two active cells. Each still schedules runs 1 through 5. This changes which complete scenarios can overlap after the existing H2 gate. The fifth regular repetition finished last among the test jobs in four of five successful full pushes. Median runner time was 4:49 per regular cell and 2:52 per XA cell. The older commit that introduced the serial cap cites parallel conflicts without identifying their cause. Current `ubuntu-latest` cells run on separate hosted runners, and the current workflow uses runner-local databases, container names, ports, logs, sentinel files and PID files. Confidence is high in the observed bottleneck and static isolation, and medium in the benefit and reliability on hosted runners because available slots and the source of the older conflict are uncertain. [Bottlenecks](BOTTLENECKS.md), [historical serial cap](https://github.com/Open-J-Proxy/ojp/commit/88a618f5e8b2a8f9c0082d31410126c13004ba07)

## Expected effect

| Runner slots | Estimated baseline wall time | Estimated pilot wall time | Estimated savings |
|---:|---:|---:|---:|
| 8 | 54:24 | 50:24 | 4:00 |
| 15 | 43:33 | 40:15 | 3:18 |
| 20 | 40:54.5 | 37:41 | 3:13.5 |
| 40 | 36:40.5 | 33:15 | 3:25.5 |
| 80 | 36:40.5 | 32:17.5 | 4:23 |

The model reuses observed job durations from the two closest full push runs and estimates 301.7 runner-minutes for both successful-run schedules. The observed pushes peaked at 15–20 concurrent jobs, where the estimated wall-time reduction is around three minutes. Apply the estimate to the full-selection shape. Narrow PRs without Java integration selection have no direct benefit, and a comparable successful first-attempt PR baseline was unavailable. The replay models slot contention and a seven-second launch allowance. Historical queue times are recorded separately. Actual overlap, startup times and failed-run consumption require hosted evidence. The pilot is downstream of the H2 gate, so there is no direct improvement in time to first test feedback. [Historical baseline](BASELINE.md), [model inputs and results](simulation.json)

## Coverage and security

All job names, event filters, suite conditions, dependencies, runner/JDK settings, matrix axes, images, database settings, test commands and fixtures compare equal before and after. The existing matrix fail-fast setting applies. Main CI Result still requires success for both multinode matrices when Java integration coverage is selected, including when a dependency failure prevents them from running. Each scenario still executes its own ordered database setup, connection-count checks, topology failure and recovery steps, Maven result check and cleanup. All other suites use the exact same job definitions. [Complete before-and-after dependency graph](BEFORE-AFTER-GRAPH.md), [test execution inventory](TEST-EXECUTION-INVENTORY.md), [full CI command inventory](ci-commands.tsv)

Both jobs restore the Java 25 JDBC archive and the shared server image from the same workflow run into isolated runner workspaces. Maven runs the direct Surefire goal against the restored classes with the existing default profile. Reactor install, generated Protobuf stubs, test classes, and the server Failsafe profile retain the audited build paths. The pilot adds no producers, writes to shared artifacts, credentials, cache changes, action dependencies or shell expressions. Fork token permissions, mirror credential conditions, publication events and the external framework dispatch remain as in the baseline. The dispatch is limited to selected push and manual events behind the H2 gate. [Current CI architecture](CURRENT-ARCHITECTURE.md)

Each scheduled matrix cell runs its existing shell command.

```bash
nohup mvn surefire:test -pl ojp-jdbc-driver -Dtest=MultinodeIntegrationTest -DmultinodeTestsEnabled=true -Dgpg.skip=true > temp/MultinodeIntegrationTest.log 2>&1 &
nohup mvn surefire:test -pl ojp-jdbc-driver -Dtest=MultinodeXAIntegrationTest -DmultinodeXATestsEnabled=true -Dgpg.skip=true -Dorg.slf4j.simpleLogger.log.org.openjproxy=DEBUG -Dorg.slf4j.simpleLogger.log.org.openjproxy.jdbc.ResultSet=INFO -Dmultinode.ojp.connection.pool.enabled=false > temp/MultinodeXAIntegrationTest.log 2>&1 &
```

## Static validation results

- Ruby Psych parsed all 16 workflows and two composite actions. Whole-file comparison against the pinned revision found only two value edits. Parsed job and step definitions matched after applying the two expected cap changes to the baseline. This comparison includes GitHub expressions, permissions, action inputs, cache and artifact configuration, and all shell blocks. `actionlint` was unavailable.
- Checked 66 job definitions, 153 direct dependency edges and 11 reusable workflow calls. Every edge resolves, the job and reusable call graphs are acyclic, and the topology matches the audit. Full Main push expansion remains 79 jobs, including eight JDBC H2 cells and ten multinode cells. Main CI Result still directly waits on all 29 predecessors.
- Reviewed selector and aggregate rules from source. Full, narrow, expected-skip, failure and cancellation scenarios retain the same selection and gate logic. `main.yml` changes use the selector's existing unknown-path fallback for full selection. CLI/API reads did not establish authoritative required-check settings.
- Inspected the root, JDBC, server and ODBC POMs and the JDBC artifact restore action statically. The default reactor, JDBC Surefire order, Java targets, opt-in server Failsafe and ODBC integration bindings have no edits. The scheduling replay reproduced the checked-in JSON. Validation used static repository inspection and the offline model only.

## Deferred candidates

| Candidate | Decision and evidence needed |
|---|---|
| Same-PR cancellation | Obtain the authoritative required-check list and validate check behavior for a superseded head on the fork. The audit could not read classic branch protection, and the implementation-phase read-only queries hit the GitHub API rate limit. The audit does not quantify runner savings. |
| H2 XA repeat removal | Preserve the named repeat until all eight broad-suite XML manifests establish equivalent positive parameter outcomes. A later change must fail when an expected case is missing, empty, skipped or failed. The audit estimates about 24 runner-seconds saved per full run. |
| Maven lifecycle, redundant commons checks and dependency caches | Measure cache restores and reactor work with hosted logs and manifests. Retain narrow-selection commons coverage and early test feedback. Validate generated sources, compiled tests, installed dependencies and runtime compatibility before dropping any invocation. |
| Client gate changes and separate image preparation | Require a maintainer decision on extra work after failures and comparable timings showing a meaningful benefit. |
| Shared server JAR, database setup and Oracle shards | Require observed build-versus-transfer timings, a standalone fallback, host readiness and isolation evidence, and class-level timing and ordering evidence for shards. |
| Wider caps, duplicate-trigger removal, live DB sharing and intra-suite parallelism | The cap-two pilot gives most of the modeled scheduling gain and the old conflict is unresolved. Push and PR runs can cover different revisions and selections. Shared state and ordering constraints rule out intra-suite parallelism based on the available evidence. |

## Hosted acceptance and reversion

After explicit authorization, compare one full baseline PR run with one full pilot PR run in the fork, against the same pinned base and with comparable runner quota and cache state. Use a workflow comment on the baseline comparison branch if needed to obtain the same full PR selection. Keep any comparison-only report collection identical in both runs. Use PR events with the existing fork secret boundaries and capture sanitized results. Repeat the pilot once if queueing or database startup confounds the comparison.

Compare check names, the H2 and final gate results, suite/job selections, and all ten multinode outcomes. Confirm that two cells actually overlap within each matrix, each cell retains its own database and OJP instances, and every connection-count and recovery step passes. Compare Maven counts and logs, and collect per-cell Surefire XML when available, keyed by matrix, repetition and case. Verify selected-failure propagation on an authorized disposable fork branch if the comparison runs do not exercise that path. Record measured wall time, queueing, peak overlap, summed runner-minutes and time to first product test separately. Adopt the pilot only if equivalent results and a reproducible wall-time improvement are observed. The [implementation plan](IMPLEMENTATION-PLAN.md) lists the comparison conditions and fork safeguards.

Revert the `Allow two concurrent cells per multinode matrix` commit to restore both caps and remove the pilot documentation in one step. The preceding audit snapshot remains available for comparison.
