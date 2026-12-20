# Current CI architecture

The reference is upstream main at **c1cf9233a8f817e12614bc16ce60b31982042f35**, confirmed through the public API and matching local main and origin/main. Source inspection used a pinned archive. The local branch was research/virtual-thread-performance at ef027c4cd34b42924da08a4ec1b02c93bb2e780f with 29 modified tracked files and existing untracked work. The sole configured remote was origin at git@github.com:felipestanzani/ojp.git. [Pinned source](https://github.com/Open-J-Proxy/ojp/tree/c1cf9233a8f817e12614bc16ce60b31982042f35)

```mermaid
flowchart TD
  S[Select suites] --> V[Java 25 verify and server JAR]
  S --> R[Resolve image tag]
  S --> B[Four JDBC artifact builders]
  S --> H[.NET, Ruby, Python and ODBC H2]
  V --> D[Build and validate slim and full images]
  R --> D
  D --> J[Eight JDBC H2 cells]
  B --> J
  H --> G[Selected H2 Integration Tests Passed]
  J --> G
  G --> M[JDBC DBs, multinode, XA and mTLS]
  G --> P[Python and ODBC DBs]
  G --> N[Framework dispatch on push or manual]
  M --> F[Main CI Result]
  P --> F
  N --> F
  G --> F
```

Main CI Result directly waits for all 29 predecessor job definitions and uses always(). A selected suite must succeed. An unselected suite can skip or succeed. A full push expands to 79 runner jobs. Main, Go, Dart, PHP and Node independently call the common selector. PRs use merge-base paths with full fallback for shared/unknown changes and detection uncertainty. Push and manual select full coverage. Node has its own H2 gate and DB fan-out. Public upstream rules exposed deletion, review and non-fast-forward rules. Classic protection returned HTTP 401, so the authoritative required check list remains unknown. [Main gate](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/main.yml#L3795), [selector](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/ci-test-selection.yml#L69), [public rules](https://api.github.com/repos/Open-J-Proxy/ojp/rules/branches/main)

## Maven and packaging

| Layer | Build and reuse |
|---|---|
| Reactor | Nine default modules. Default Java target 11, server 25, starter 17. Wrapper pins Maven 3.9.16. Most Java CI jobs use runner Maven. gRPC commons generates protocol classes used by JDBC and server. API supplies datasource and XA providers. Server packages those implementations. JDBC uses gRPC commons and OJP Testcontainers in tests. |
| Java verify | Skip-tests clean install still compiles tests and packages upstream modules. Subsequent verify revisits phases including packaging, executes tests in selected modules, and uses installed artifacts for unselected dependencies. The Java 25 executable JAR goes to the same-run image producer. |
| JDBC build | Each matrix cell first installs common reactor dependencies on JDK 25, then runs a second clean install with -am on that cell's JDK. The archive carries JDBC target and local org/openjproxy Maven artifacts. Dedicated downstream jobs use direct surefire:test to avoid the compile lifecycle. |
| Failsafe | Opt-in server docker-build profile binds image build and Failsafe integration-test and verify for OjpDockerImageIT. Main validates the JAR and both images with scripts. The run-ojp-server profile is separate and opt-in. |
| ODBC | The odbc-integration-tests reactor profile adds the ODBC module. Engine profiles select JDBC dependencies. The native harness is bound through exec at integration-test, with driver copy in pre-integration-test. Surefire skipTests leaves that native invocation enabled. |
| Releases | Manual Maven/Docker and ODBC releases have approval/publish gates. ODBC packaging includes Linux x64/arm64, macOS Intel/arm64 and Windows x64/x86. The Docker-only publication and base image refresh are separate workflows. |

[Root POM](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/pom.xml#L15), [JDBC POM](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/ojp-jdbc-driver/pom.xml#L166), [server Failsafe](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/ojp-server/pom.xml#L434), [ODBC native binding](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/ojp-odbc-integration/pom.xml#L114)

## Database infrastructure

| Engine | Provisioning and isolation |
|---|---|
| H2 | Embedded per OJP JVM in eight JDBC matrix cells, with separate LOB-release OJP. Each non-Java H2 job owns its server/harness. Python and Node include separate topology and fixture cases. |
| PostgreSQL 17 | Docker and pg_isready, prepared transactions enabled, dedicated budget databases and several OJP configurations for XA, enhancer, mTLS, LOB and multinode. Python, Node and native suites provision independently. |
| MySQL 8.0 / MariaDB 10.11 | Actions services with database health checks. JDBC has independent LOB and mTLS server coverage. Python and Node provision per engine. ODBC MariaDB job also runs MySQL 8.4 via its harness. |
| CockroachDB v24.3.4 | Single-node Docker with readiness checks and PostgreSQL JDBC driver. Python, Node and native jobs launch isolated instances. |
| DB2 11.5.8.0 | Privileged IBM container, log and SQL readiness, instance schema. Each JDBC cell reuses DB2 for its sequential JDBC/XA/mTLS/failover scenarios. Python, Node and native jobs each own an instance. |
| Oracle XE 21 full | Actions service, health checks and explicit XA grants. Four JDBC cells and separate mTLS. Native ODBC uses its own Docker/SQL*Plus checks. |
| SQL Server 2022 | Ordinary JDBC uses a singleton Testcontainers helper and database bootstrap inside its SQLServer* test step. The mTLS, Python, Node and ODBC jobs provision separate containers. |

Actions initializes service containers before checkout. Manual starts often combine image pull, checks and SQL initialization. Scripts, Testcontainers and runner teardown own cleanup. No Compose-dependent CI job was found in the pinned snapshot. Fixtures create/drop SQL objects inside suites. [Main DB setup](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/main.yml#L1570), [ODBC harness](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/scripts/run-odbc-maven-tests.sh#L92)

## Caching and trust

Setup-java Maven caches use platform, architecture, package manager and dependency file hash. The default key has no JDK version, so a second setup can restore the same cache. JDBC artifact restoration follows Java setup and keeps versioned build outputs tied to the same run. The driver-file cache keys on the download script and POMs. Buildx scopes are ojp-server-ci and ojp-server-full-ci. GHCR supplies base mirrors with Docker Hub fallback. ODBC packaging caches vcpkg binaries by platform/toolchain inputs. JAR, shared image and JDBC archives have short retention, typically one day. Mirror credentials apply only to trusted main/LTS push/manual and PRs use direct access. The retry wrapper performs up to three Maven attempts for matching dependency HTTP 429, with 60/120 s default backoff. Direct Surefire calls bypass that wrapper. [setup-java cache](https://github.com/actions/setup-java#caching-packages-dependencies), [image build](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/main.yml#L217), [retry script](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/scripts/mvn-with-rate-limit-retry.sh)

Main and client PR workflows have no explicit superseded-run cancellation. Main/LTS push filters already separate normal feature-branch pushes from PR events. Merge pushes provide post-merge validation of a potentially different SHA and broader suite selection. Meterian has broad push and schedule triggers. The framework dispatch uses a secret and only runs on selected push/manual paths. [Workflow inventory](WORKFLOW-INVENTORY.md), [exact graph](workflow-graph.json)

**Confidence** — High for topology, event conditions and build contracts. Medium for effective per-class coverage until invocation reports exist.
