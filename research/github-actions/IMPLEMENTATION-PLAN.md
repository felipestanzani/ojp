# Implementation and remote validation plan

## Independent pull requests

1. **Evidence and bounded matrix pilot.** Pin a fork branch to the audit baseline or record a new baseline if upstream moved. In the fork only, collect per-invocation reports on the baseline and use the same CI reference/event/runner class for a comparison. Modify only max-parallel from 1 to 2 in the two multinode matrices once approved. Keep [regular matrix](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/main.yml#L2613), [XA matrix](https://github.com/Open-J-Proxy/ojp/blob/c1cf9233a8f817e12614bc16ce60b31982042f35/.github/workflows/main.yml#L3025) and Main CI Result job names, dependencies and conditions. The exact GitHub-run test commands remain

   ```bash
   nohup mvn surefire:test -pl ojp-jdbc-driver -Dtest=MultinodeIntegrationTest -DmultinodeTestsEnabled=true -Dgpg.skip=true > temp/MultinodeIntegrationTest.log 2>&1 &
   nohup mvn surefire:test -pl ojp-jdbc-driver -Dtest=MultinodeXAIntegrationTest -DmultinodeXATestsEnabled=true -Dgpg.skip=true -Dorg.slf4j.simpleLogger.log.org.openjproxy=DEBUG -Dorg.slf4j.simpleLogger.log.org.openjproxy.jdbc.ResultSet=INFO -Dmultinode.ojp.connection.pool.enabled=false > temp/MultinodeXAIntegrationTest.log 2>&1 &
   ```

2. **Superseded PR cancellation.** Confirm required checks from a maintainer with branch settings access. Use an event-scoped workflow key that includes workflow name and PR number. Use a unique run ID for events outside PR, so pushes, manual dispatch and publisher work stay independent. Validate two commits to the same PR and simultaneous different PRs. Keep job names and the existing selector. Base filters and the node/ODBC reusable workflow invocation rules remain as recorded. [GitHub concurrency semantics](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency)
3. **Coverage-backed H2 XA dedup.** Keep the first broad command in each H2 cell. Use its report to require each expected H2 XA CSV invocation to pass. Treat missing, skipped, failed or error cases as a failed gate. Perform historical-equivalent current/new report comparison before removing the second command. The resulting CI test invocation is

   ```bash
   mvn surefire:test -pl ojp-jdbc-driver -Dgpg.skip=true -DenableH2Tests=true -DenableLobReleaseServer=true -DenableServerPriorityTests=${{ matrix.java-version == 25 }}
   ```

4. **Build, cache and gate proposals as separate changes.** The two inherited JDBC builder commands are the skip-tests dependencies install on Java 25 and the skip-tests driver install on the matrix JDK. Keep both until effective reactor scope and binary compatibility are measured. A client-only preliminary gRPC install removal candidate would retain mvn clean install -pl ojp-server -am -DskipTests -Dgpg.skip=true, but adoption needs a downstream consumer and generated artifacts check in each client. Judge commons dedup with early test feedback and Java selection. Own-client gating requires a policy decision about spending on failed runs. Shared JAR requires a fallback producer path and has no approved exact replacement command at this stage. [Full current commands](ci-commands.tsv)

## Static validation before an authorized remote run

- Parse affected YAML with an available parser and inspect exact GitHub expressions, default status functions, reusable workflow inputs, permissions and DAG acyclicity. Expand the Java × image and engine matrices. Diff normalized before/after job definitions and test command/flag signatures, excluding the expressly approved scheduling or dedup change.
- For Main, audit documentation-only, JDBC-only, starter-only, each client-only, shared/unknown, failed selector, push and manual scenarios. Simulate selected failure, cancellation and expected skip into final status. Treat cross-repository dispatch and release as distinct trust paths.
- Compare expected coverage keyed by workflow/job, suite, module, Maven profile, database/image, JDK, executor settings, logical class/method and fixture ID. Maintain existing required logical cases and infrastructure coverage. Artifact names should encode run, job/matrix cell and invocation. Keep compilation and OJP execution off the local machine.

## Minimal fork validation after explicit authorization

- Record the historical comparable reference and available runner quota. Use a GitHub-hosted PR in the user's fork against a test base with equivalent CI workflow availability. A change to main.yml selects broad coverage through the unknown-path fallback. Prefer a PR event for consistent secretless behavior. Manual full runs can attempt the framework dispatch requiring INTEGRATION_REPO_PAT. The fork should keep the upstream dispatch boundary and report any unavailable external check separately. Keep publishing, trusted credentials and reusable workflows isolated.
- Run one full baseline and one full candidate on hosted runners with the same selection and comparable cache state. Use one additional candidate repeat if DB startup or queueing dominates the comparison. Capture timestamps, matrix overlap, queue/runner minute breakdown, image transfer and cache outcomes. Preserve login/token boundaries and only upload deduplicated keyed test outcomes plus sanitized workflow logs.
- Compare all ten multinode run outcomes, connection-count assertions, topology recovery steps, runner-local service ownership and final status. If the old conflict reappears, restore the serial cap and attribute the failure before redesign. For a cancellation or gate change, add a selected failure or superseded-head case only on the authorized fork. For H2 dedup, require the existing XA CSV row cases and failure-on-skip acceptance criteria.
- Record observed before/after wall time, time to first product test, aggregate runner-minutes and test coverage separately from historical baseline and model. The primary acceptance case for cap two is intact scenario coverage under overlap and a reproducible reduction at comparable capacity.

Actual GitHub-hosted execution, branch pushes and workflow dispatch require explicit user authorization. Runtime conclusions are pending that validation.
