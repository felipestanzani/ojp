# Workflow inventory

The snapshot is pinned to upstream main. The job tables use job IDs, source lines, expanded static matrices and exact `needs`. `workflow-graph.json` contains the full source conditions, triggers, permissions, runner labels, matrix definitions, container declarations with credential values omitted, action/cache/artifact inputs by reference, and job-level timeouts. `ci-commands.tsv` points to the exact shell blocks and lists command lines and selectors for Maven and native test tooling. Blank timeouts and permissions inherit GitHub or repository defaults. Steps without `continue-on-error` fail the job on a nonzero result. Maven retry behavior is documented in CURRENT-ARCHITECTURE.md.

## Select affected CI suites

[ci-test-selection.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/ci-test-selection.yml)

Triggers `{"workflow_call":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `select` L43 | `"ubuntu-latest"` | — | — | — |

## C++ ODBC database integration

[cpp-odbc-database-integration.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/cpp-odbc-database-integration.yml)

Triggers `{"workflow_call":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `integration` L19 | `"ubuntu-latest"` | — | — | 90 |

## Dart H2 L1 Integration

[dart-h2-l1.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/dart-h2-l1.yml)

Triggers `{"push":{"branches":["main","lts/**"]},"pull_request":{"branches":["main","lts/**"]},"workflow_dispatch":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `detect-changes` L28 | `"./.github/workflows/ci-test-selection.yml"` | — | — | — |
| `dart-h2-l1-integration` L33 | `"ubuntu-latest"` | detect-changes | — | — |
| `dart-ci-result` L127 | `"ubuntu-latest"` | detect-changes, dart-h2-l1-integration | — | — |

## OJP Server Docker Image Build

[docker-build.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/docker-build.yml)

Triggers `{"workflow_dispatch":{}}`. Workflow permissions —. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `build-docker-image` L17 | `"ubuntu-latest"` | — | — | — |

## Go H2 Integration

[go-h2.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/go-h2.yml)

Triggers `{"push":{"branches":["main","lts/**"]},"pull_request":{"branches":["main","lts/**"]},"workflow_dispatch":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `detect-changes` L32 | `"./.github/workflows/ci-test-selection.yml"` | — | — | — |
| `go-h2-integration` L37 | `"ubuntu-latest"` | detect-changes | — | — |
| `go-ci-result` L156 | `"ubuntu-latest"` | detect-changes, go-h2-integration | — | — |

## Main CI

[main.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/main.yml)

Triggers `{"push":{"branches":["main","lts/**"]},"pull_request":{"branches":["main","lts/**"]},"workflow_dispatch":{}}`. Workflow permissions `{"contents":"read","packages":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `detect-changes` L72 | `"./.github/workflows/ci-test-selection.yml"` | — | — | — |
| `java-verify` L77 | `"ubuntu-latest"` | detect-changes | — | — |
| `resolve-version` L153 | `"ubuntu-latest"` | detect-changes | — | — |
| `build-ojp-image` L184 | `"ubuntu-latest"` | detect-changes, java-verify, resolve-version | — | — |
| `build-jdbc` L320 | `"ubuntu-latest"` | detect-changes | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `build-test` L389 | `"ubuntu-latest"` | detect-changes, java-verify, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25],"image-variant":["slim","full"]}}` | — |
| `dotnet-crud-test` L497 | `"ubuntu-latest"` | detect-changes | — | — |
| `ruby-dbi-test` L590 | `"ubuntu-latest"` | detect-changes | — | — |
| `python-h2-l1` L685 | `"ubuntu-latest"` | detect-changes | — | 20 |
| `python-postgres-test` L955 | `"ubuntu-latest"` | detect-changes, h2-integration-gate | — | 30 |
| `python-database-test` L1254 | `"ubuntu-latest"` | detect-changes, h2-integration-gate | `{"fail-fast":false,"matrix":{"database":["mysql","mariadb","oracle","sqlserver","db2","cockroachdb"]}}` | 90 |
| `postgres-test` L1570 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `mysql-test` L1768 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `mariadb-test` L1895 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `cockroachdb-test` L2006 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `db2-test` L2109 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `multinode-test` L2613 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"max-parallel":1,"matrix":{"run":[1,2,3,4,5]}}` | — |
| `multinode-xa-test` L3025 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"max-parallel":1,"matrix":{"run":[1,2,3,4,5]}}` | — |
| `oracle-test` L3471 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `sqlserver-tests` L3646 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"java-version":[11,17,21,25]}}` | — |
| `cpp-odbc-test` L3744 | `"ubuntu-latest"` | detect-changes | — | — |
| `h2-integration-gate` L3795 | `"ubuntu-latest"` | detect-changes, build-test, dotnet-crud-test, ruby-dbi-test, python-h2-l1, cpp-odbc-test | — | — |
| `cpp-odbc-postgres-test` L3839 | `"ubuntu-latest"` | detect-changes, h2-integration-gate | — | — |
| `cpp-odbc-mariadb-test` L3889 | `"ubuntu-latest"` | detect-changes, h2-integration-gate | — | — |
| `cpp-odbc-sqlserver-test` L3939 | `"ubuntu-latest"` | detect-changes, h2-integration-gate | — | — |
| `cpp-odbc-other-databases` L3983 | `"./.github/workflows/cpp-odbc-database-integration.yml"` | detect-changes, h2-integration-gate | `{"fail-fast":false,"matrix":{"database":["oracle","db2","cockroachdb"]}}` | — |
| `notify-integration` L3999 | `"ubuntu-latest"` | detect-changes, h2-integration-gate | — | — |
| `jdbc-mtls-test` L4011 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | — | — |
| `jdbc-mtls-multidb-test` L4172 | `"ubuntu-latest"` | detect-changes, h2-integration-gate, resolve-version, build-ojp-image, build-jdbc | `{"fail-fast":false,"matrix":{"database":["mysql","mariadb","oracle","sqlserver"]}}` | — |
| `main-ci-result` L4414 | `"ubuntu-latest"` | detect-changes, java-verify, resolve-version, build-ojp-image, build-jdbc, build-test, dotnet-crud-test, ruby-dbi-test, python-h2-l1, python-postgres-test, python-database-test, cpp-odbc-test, h2-integration-gate, postgres-test, mysql-test, mariadb-test, cockroachdb-test, db2-test, multinode-test, multinode-xa-test, jdbc-mtls-test, jdbc-mtls-multidb-test, oracle-test, sqlserver-tests, cpp-odbc-postgres-test, cpp-odbc-mariadb-test, cpp-odbc-sqlserver-test, cpp-odbc-other-databases, notify-integration | — | — |

## Meterian Scanner

[meterian-scanner.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/meterian-scanner.yml)

Triggers `{"push":{"branches-ignore":["**meterian-bot/pr**"]},"schedule":[{"cron":"0 0 * * *"}],"workflow_dispatch":null}`. Workflow permissions —. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `branches` L12 | `"ubuntu-latest"` | — | — | — |
| `meterian_scan` L29 | `"ubuntu-latest"` | branches | `{"fail-fast":false,"matrix":{"branch":"${{ fromJson(needs.branches.outputs.list) }}"}}` | — |

## Node client integration

[node-client-integration.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/node-client-integration.yml)

Triggers `{"push":{"branches":["main","lts/**"]},"pull_request":{"branches":["main","lts/**"]},"workflow_dispatch":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `detect-changes` L19 | `"./.github/workflows/ci-test-selection.yml"` | — | — | — |
| `h2-integration` L24 | `"ubuntu-latest"` | detect-changes | — | 45 |
| `oracle-integration` L143 | `"./.github/workflows/node-oracle-integration.yml"` | detect-changes, h2-integration | — | — |
| `db2-integration` L152 | `"./.github/workflows/node-db2-integration.yml"` | detect-changes, h2-integration | — | — |
| `cockroachdb-integration` L159 | `"./.github/workflows/node-cockroachdb-integration.yml"` | detect-changes, h2-integration | — | — |
| `integration` L166 | `"ubuntu-latest"` | detect-changes, h2-integration | `{"fail-fast":false,"matrix":{"database":"${{ fromJSON(needs.detect-changes.outputs.node == 'true' && '[\"postgres\",\"mysql\",\"mariadb\",\"sqlserver\"]' &#124;&#124; '[\"postgres\",\"sqlserver\"]') }}"}}` | 45 |

## Node CockroachDB integration

[node-cockroachdb-integration.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/node-cockroachdb-integration.yml)

Triggers `{"workflow_call":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `integration` L15 | `"ubuntu-latest"` | — | — | 45 |

## Node DB2 integration

[node-db2-integration.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/node-db2-integration.yml)

Triggers `{"workflow_call":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `integration` L15 | `"ubuntu-latest"` | — | — | 45 |

## Node Oracle integration

[node-oracle-integration.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/node-oracle-integration.yml)

Triggers `{"workflow_call":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `oracle-integration` L15 | `"ubuntu-latest"` | — | — | 90 |

## ODBC release archives

[odbc-release-build.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/odbc-release-build.yml)

Triggers `{"workflow_call":{},"pull_request":{"paths":[".github/workflows/odbc-release-build.yml",".github/workflows/release-odbc.yml",".github/workflows/release.yml","ojp-client-cpp-odbc/**","ojp-grpc-contract/proto/**","scripts/odbc-release-plan.py","scripts/package-odbc-release.py","scripts/checksum-odbc-release.py","scripts/check_odbc_exports.py","scripts/test_odbc_exports.py","scripts/test*odbc-release*.py"]}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `packaging-tests` L28 | `"ubuntu-latest"` | — | — | — |
| `build` L41 | `"${{ matrix.runner }}"` | — | `{"fail-fast":false,"matrix":{"include":[{"platform":"linux-x86_64","runner":"ubuntu-24.04","triplet":"x64-linux"},{"platform":"linux-aarch64","runner":"ubuntu-24.04-arm","triplet":"arm64-linux"},{"platform":"macos-x86_64","runner":"macos-15-intel","triplet":"x64-osx"},{"platform":"macos-arm64","runner":"macos-15","triplet":"arm64-osx"},{"platform":"windows-x64","runner":"windows-2022","triplet":"x64-windows-static","arch":"x64"},{"platform":"windows-x86","runner":"windows-2022","triplet":"x86-windows-static","arch":"x86"}]}}` | 180 |

## PHP PDO CRUD Test (H2)

[php-pdo-crud-test.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/php-pdo-crud-test.yml)

Triggers `{"push":{"branches":["main","lts/**"]},"pull_request":{"branches":["main","lts/**"]},"workflow_dispatch":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `detect-changes` L19 | `"./.github/workflows/ci-test-selection.yml"` | — | — | — |
| `php-pdo-crud-test` L24 | `"ubuntu-latest"` | detect-changes | — | — |
| `php-ci-result` L121 | `"ubuntu-latest"` | detect-changes, php-pdo-crud-test | — | — |

## Refresh CI base-image mirrors

[refresh-ci-base-images.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/refresh-ci-base-images.yml)

Triggers `{"schedule":[{"cron":"23 4 * * 1"}],"workflow_dispatch":null,"push":{"branches":["main"],"paths":[".github/workflows/refresh-ci-base-images.yml","ojp-server/Dockerfile"]}}`. Workflow permissions `{"contents":"read"}`. Concurrency `{"group":"refresh-ci-base-images","cancel-in-progress":false}`.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `mirror` L21 | `"ubuntu-latest"` | — | — | — |

## Release ODBC

[release-odbc.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/release-odbc.yml)

Triggers `{"workflow_dispatch":{},"workflow_call":{}}`. Workflow permissions `{"contents":"read"}`. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `authorize` L31 | `"ubuntu-latest"` | — | — | — |
| `approval` L51 | `"ubuntu-latest"` | authorize | — | — |
| `plan` L60 | `"ubuntu-latest"` | authorize, approval | — | — |
| `build` L92 | `"./.github/workflows/odbc-release-build.yml"` | plan | — | — |
| `verify` L101 | `"ubuntu-latest"` | plan, build | — | — |
| `publish` L125 | `"ubuntu-latest"` | plan, verify | — | — |
| `summary` L164 | `"ubuntu-latest"` | plan, build, verify, publish | — | — |

## Release to Maven Central & Docker Hub

[release.yml](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/release.yml)

Triggers `{"workflow_dispatch":{}}`. Workflow permissions —. Concurrency —.

| Job and source line | Runner or reusable workflow | Needs | Matrix and settings | Timeout (min) |
|---|---|---|---|---|
| `plan-odbc` L113 | `"ubuntu-latest"` | — | — | — |
| `release` L154 | `"ubuntu-latest"` | plan-odbc | — | — |
| `release-odbc` L659 | `"./.github/workflows/release-odbc.yml"` | plan-odbc, release | — | — |

## Job families and toolchains

- Main runs Java 25 builds and Java 11/17/21/25 driver runners with Java 25 OJP. The Main diagram, service images and lifecycle differences are in [Current architecture](CURRENT-ARCHITECTURE.md).
- Dart, Go and PHP each set up their own language runtime, build the Java 25 server, install JDBC drivers, start H2 OJP, run client tests and assert a selected aggregate at the end. .NET and Ruby do equivalent setup within Main.
- The Node workflows use Java 25 and Node plus npm cache. The main Node workflow includes H2 unit/adapter and server integration, followed by an expression-driven matrix. Oracle, DB2 and CockroachDB execute in separately called Ubuntu workflow jobs. Their step details and service conditions are in the graph.
- Main's C++ native integration jobs call a Maven reactor profile which invokes the native harness. ODBC packaging is a separate PR or reusable workflow with its own six-platform matrix, package verification, build dependency cache and artifacts. The native publication workflow authorizes, approves, plans, builds, verifies and publishes in separate steps.
- The standalone server Docker publication and combined release are manually gated. Base-image mirrors refresh on their weekly schedule, explicit dispatch or matching main paths. Meterian fans out over a computed branch list, with workflow behavior and token references in source.
- Explicit timeouts and failure handling are listed with job definitions. Graph steps identify their own conditions, retries embodied in shell scripts, and action settings. Treat a missing permissions section as inherited, and reusable workflow permissions as limited by the caller.
