# Test execution inventory

[Java test inventory](java-test-inventory.tsv) lists 264 source-level class candidates, including 149 JDBC, 89 server, nine gRPC commons, eight XA pool, three datasource API, three Spring starter and one each in Hikari, DBCP and OJP Testcontainers. Entries carry source, flags, CSVs, annotations, resource markers, CI JDK and assignment hints. Default naming and annotations are screening signals. Runtime assumptions, inherited methods, parameter providers and database-filtered CSV rows determine actual executions. [CSV fixture row and engine hints](csv-fixtures.tsv), [CI commands](ci-commands.tsv), [workflow matrix](workflow-graph.json)

| Category | Current coverage and order |
|---|---|
| Module verification | JDK 25 selected reactor covers server/database-independent units, fixture-backed server tests, resource/concurrency behavior, pool SPI and providers, XA commons, gRPC commons, Testcontainers and starter. Selected JDBC units also run in broad engine invocations. |
| JDBC H2 | Four JDKs × both image variants. Main H2 suite with LOB-release server, JDK 25 server-priority setting, then named H2 XA follow-up. JDBC uses default Maven profile. |
| JDBC databases | PostgreSQL, MySQL, MariaDB, CockroachDB, DB2 and Oracle run broad Surefire selection with their engine flags on JDK 11/17/21/25. SQL Server filters to SQLServer* across those four JDKs. |
| PostgreSQL scenarios | Broad suite, then JDK 25 budget healthy and budget redistributed after stop, plus explicit enhancer test on all four JDKs. Separate PostgreSQL mTLS. |
| XA and multinode | Five regular and five XA repetitions on JDK 25. DB2 mTLS uses dedicated selectors and a serial positive, negative, failover and recovery sequence per cell. Additional JDK 25 mTLS cells cover MySQL, MariaDB, Oracle and SQL Server. |
| Native and language clients | Main H2 runs .NET, Ruby, Python and C++ ODBC. Python also checks mTLS and multinode. Go, Dart, PHP and Node H2 sit in sibling workflows. Python and ODBC follow Main's H2 gate with database-specific groups. Node follows its own H2 gate with four ordinary DB cells plus Oracle/DB2/CockroachDB reusable jobs for driver selection. TypeORM-only selects PostgreSQL/SQL Server and its own H2 checks. |
| Packaging and compatibility | Java 25 JAR and slim/full Docker validation, selected starter verification and native six-platform ODBC packaging. Server OjpDockerImageIT is associated with the opt-in Failsafe profile. |
| Executor-specific cases | Upstream workflows have no separate executor axis. Server configuration tests include explicit settings such as ojp.server.virtualThreads.enabled=false in ServerConfigurationTest. Preserve all defaults and explicit property tests. |

## Dependency review

| Candidate parallel work | Classification | Static evidence |
|---|---|---|
| Existing DB jobs on separate hosted runners | Supported by static evidence | Fresh database and OJP per job. Fixed TCP ports, names, report paths and environment are runner-local. Shared producer outputs are restored into separate workspaces. |
| Multinode repetitions on separate hosted runners | Requires remote validation | Postgres, OJP ports 10591/10592 and fixed temp logs are runner-local. The serial cap was added after a parallel conflict, without a mechanism in the commit. Keep each cell's background child, connection counts, server kills/restarts and keepalive handling in order. |
| Concurrent JDBC classes/methods in one JVM | Unsafe without test changes | JDBC Surefire explicitly documents alphabetical order for driver conflicts. DatasourcePropertiesLoaderSystemPropertyTest and ClientThrottleManagerTest change JVM-global properties. MultinodeFailoverTest declares method order. Separate forks may still share OJP, schema and fixture state. |
| Concurrent suites sharing database and server | Unsafe without test changes | Tests create/drop named tables, reuse instance schema such as DB2INST1, and change shared server state. XA scenario IDs and DB2 failover/mTLS assertions depend on sequential setup and cleanup. |
| Oracle shards with separate DB/OJP | Inconclusive | Runner isolation is feasible. Class timing, order dependencies, unique schema and exact scenario partitions need proof. Preserve per-shard order and artifact/fixture key. |
| Manual DB start overlapping Java prep | Requires remote validation | Docker and SQL initialization can start independently of Java setup only where the script can keep the same health and exit checks. Actions-service startup happens before steps. |
| Maven reactor -T and sharing test bytecode across JDKs | Inconclusive | Generated sources, plugin thread safety, lifecycle phases, test process resources, artifact shading, JDK/API compatibility and test bytecode matter. Preserve four build and test runtimes. |

Unpinned local Surefire report files exist in JDBC, server and XA commons, including branch-specific classes. The inventory uses upstream source and historical CI steps, so it assigns no unverified upstream class timing. Step reports in remote validation must be captured before another Surefire invocation overwrites them. [Surefire inclusion rules](https://maven.apache.org/surefire-archives/surefire-3.2.5/maven-surefire-plugin/examples/inclusion-exclusion.html), [JDBC order](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/ojp-jdbc-driver/pom.xml#L166), [historical serial cap](https://github.com/Open-J-Proxy/ojp/commit/88a618f5e8b2a8f9c0082d31410126c13004ba07)

**Confidence** — High for the workflow-level combinations and explicit hazards. Medium for effective class assignment. Low for timing or independence of an untested class shard.
