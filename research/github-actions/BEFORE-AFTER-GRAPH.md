# Before and after workflow dependency graph

The table lists every job and its direct `needs` predecessors in both revisions. Within a workflow, each predecessor points to the job on that row. A reusable workflow call expands at the caller job and must finish for that job to finish. The only scheduling changes are the two matrix caps shown in the last column.

The [audit graph](workflow-graph.json) gives the matrix definitions, conditions, triggers, permissions, runner types and steps for all workflows at the pinned revision. Those definitions apply to the candidate with the two cap changes below. Matrix fan-in still requires the selected matrix result. A dash in the last column means the job has no explicit matrix cap in either revision.

| Workflow | Job | Direct predecessors (before and after) | Reusable workflow called (before and after) | Explicit matrix cap before → after |
|---|---|---|---|---|
| `ci-test-selection.yml` | `select` | — | — | — |
| `cpp-odbc-database-integration.yml` | `integration` | — | — | — |
| `dart-h2-l1.yml` | `detect-changes` | — | `ci-test-selection.yml` | — |
| `dart-h2-l1.yml` | `dart-h2-l1-integration` | `detect-changes` | — | — |
| `dart-h2-l1.yml` | `dart-ci-result` | `detect-changes`, `dart-h2-l1-integration` | — | — |
| `docker-build.yml` | `build-docker-image` | — | — | — |
| `go-h2.yml` | `detect-changes` | — | `ci-test-selection.yml` | — |
| `go-h2.yml` | `go-h2-integration` | `detect-changes` | — | — |
| `go-h2.yml` | `go-ci-result` | `detect-changes`, `go-h2-integration` | — | — |
| `main.yml` | `detect-changes` | — | `ci-test-selection.yml` | — |
| `main.yml` | `java-verify` | `detect-changes` | — | — |
| `main.yml` | `resolve-version` | `detect-changes` | — | — |
| `main.yml` | `build-ojp-image` | `detect-changes`, `java-verify`, `resolve-version` | — | — |
| `main.yml` | `build-jdbc` | `detect-changes` | — | — |
| `main.yml` | `build-test` | `detect-changes`, `java-verify`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `dotnet-crud-test` | `detect-changes` | — | — |
| `main.yml` | `ruby-dbi-test` | `detect-changes` | — | — |
| `main.yml` | `python-h2-l1` | `detect-changes` | — | — |
| `main.yml` | `python-postgres-test` | `detect-changes`, `h2-integration-gate` | — | — |
| `main.yml` | `python-database-test` | `detect-changes`, `h2-integration-gate` | — | — |
| `main.yml` | `postgres-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `mysql-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `mariadb-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `cockroachdb-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `db2-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `multinode-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | 1 → 2 |
| `main.yml` | `multinode-xa-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | 1 → 2 |
| `main.yml` | `oracle-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `sqlserver-tests` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `cpp-odbc-test` | `detect-changes` | — | — |
| `main.yml` | `h2-integration-gate` | `detect-changes`, `build-test`, `dotnet-crud-test`, `ruby-dbi-test`, `python-h2-l1`, `cpp-odbc-test` | — | — |
| `main.yml` | `cpp-odbc-postgres-test` | `detect-changes`, `h2-integration-gate` | — | — |
| `main.yml` | `cpp-odbc-mariadb-test` | `detect-changes`, `h2-integration-gate` | — | — |
| `main.yml` | `cpp-odbc-sqlserver-test` | `detect-changes`, `h2-integration-gate` | — | — |
| `main.yml` | `cpp-odbc-other-databases` | `detect-changes`, `h2-integration-gate` | `cpp-odbc-database-integration.yml` | — |
| `main.yml` | `notify-integration` | `detect-changes`, `h2-integration-gate` | — | — |
| `main.yml` | `jdbc-mtls-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `jdbc-mtls-multidb-test` | `detect-changes`, `h2-integration-gate`, `resolve-version`, `build-ojp-image`, `build-jdbc` | — | — |
| `main.yml` | `main-ci-result` | `detect-changes`, `java-verify`, `resolve-version`, `build-ojp-image`, `build-jdbc`, `build-test`, `dotnet-crud-test`, `ruby-dbi-test`, `python-h2-l1`, `python-postgres-test`, `python-database-test`, `cpp-odbc-test`, `h2-integration-gate`, `postgres-test`, `mysql-test`, `mariadb-test`, `cockroachdb-test`, `db2-test`, `multinode-test`, `multinode-xa-test`, `jdbc-mtls-test`, `jdbc-mtls-multidb-test`, `oracle-test`, `sqlserver-tests`, `cpp-odbc-postgres-test`, `cpp-odbc-mariadb-test`, `cpp-odbc-sqlserver-test`, `cpp-odbc-other-databases`, `notify-integration` | — | — |
| `meterian-scanner.yml` | `branches` | — | — | — |
| `meterian-scanner.yml` | `meterian_scan` | `branches` | — | — |
| `node-client-integration.yml` | `detect-changes` | — | `ci-test-selection.yml` | — |
| `node-client-integration.yml` | `h2-integration` | `detect-changes` | — | — |
| `node-client-integration.yml` | `oracle-integration` | `detect-changes`, `h2-integration` | `node-oracle-integration.yml` | — |
| `node-client-integration.yml` | `db2-integration` | `detect-changes`, `h2-integration` | `node-db2-integration.yml` | — |
| `node-client-integration.yml` | `cockroachdb-integration` | `detect-changes`, `h2-integration` | `node-cockroachdb-integration.yml` | — |
| `node-client-integration.yml` | `integration` | `detect-changes`, `h2-integration` | — | — |
| `node-cockroachdb-integration.yml` | `integration` | — | — | — |
| `node-db2-integration.yml` | `integration` | — | — | — |
| `node-oracle-integration.yml` | `oracle-integration` | — | — | — |
| `odbc-release-build.yml` | `packaging-tests` | — | — | — |
| `odbc-release-build.yml` | `build` | — | — | — |
| `php-pdo-crud-test.yml` | `detect-changes` | — | `ci-test-selection.yml` | — |
| `php-pdo-crud-test.yml` | `php-pdo-crud-test` | `detect-changes` | — | — |
| `php-pdo-crud-test.yml` | `php-ci-result` | `detect-changes`, `php-pdo-crud-test` | — | — |
| `refresh-ci-base-images.yml` | `mirror` | — | — | — |
| `release-odbc.yml` | `authorize` | — | — | — |
| `release-odbc.yml` | `approval` | `authorize` | — | — |
| `release-odbc.yml` | `plan` | `authorize`, `approval` | — | — |
| `release-odbc.yml` | `build` | `plan` | `odbc-release-build.yml` | — |
| `release-odbc.yml` | `verify` | `plan`, `build` | — | — |
| `release-odbc.yml` | `publish` | `plan`, `verify` | — | — |
| `release-odbc.yml` | `summary` | `plan`, `build`, `verify`, `publish` | — | — |
| `release.yml` | `plan-odbc` | — | — | — |
| `release.yml` | `release` | `plan-odbc` | — | — |
| `release.yml` | `release-odbc` | `plan-odbc`, `release` | `release-odbc.yml` | — |

The `notify-integration` job also dispatches `ojp-updated` to `Open-J-Proxy/ojp-framework-integration` on eligible push or manual runs. That dispatch is an external side effect, and Main CI Result waits for the dispatch job result. See [Current CI architecture](CURRENT-ARCHITECTURE.md) for artifact flow and the observed critical path.
