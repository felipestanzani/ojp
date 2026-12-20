# Proposed architecture and estimates

Keep selection, producer artifact boundaries, Java/H2 matrices, database matrix and the final status job. First pilot a cap of two for each of the five-cell regular and XA multinode matrices. Schedule each whole topology scenario on an independent runner. Keep the H2 gate before the matrix. Give Oracle and multinode an early post-gate position where a separate scheduling design can enforce it. YAML declaration order alone offers no queue priority guarantee.

Once the low-risk changes are measured, consider own-client H2 successors for Python and C++ and retain the aggregate H2 result as a final requirement. Check the extra work on failed H2 runs before choosing this trade-off. Keep PostgreSQL healthy/degraded budgets, enhancer, XA and mTLS scenarios as distinct cases. Keep DB2's ordered cases in one job per JDK to reuse initialization. Hold Oracle sharding until per-class data and isolation checks are available.

## Offline scenario replay

The model replays all 79 successful job durations from each of five full push runs, with the two closest runs used for the table. It uses the checked-in dependency graph and matrix caps. It has a seven-second per-dependency launch allowance and runner limits of 8, 15, 20, 40 and 80. Runner durations carry observed setup, database initialization, artifact transfer and cache behavior. The replay does not add historical queue delays on top of synthetic occupancy. It cannot reproduce external runner availability, ordering, cache misses or service variability. The priority scenario uses duration-aware ordering as a sensitivity test. GitHub's default scheduling cannot enforce that ordering. The split-producer model starts the image after Java install and still requires Java verify before H2. It assumes 4 s to hand off the build and 8 s to restore and verify the reactor workspace. The shared-build model assumes an 8 s artifact handling/validation allowance and a dependency on Java verify. The idealized Oracle split replaces the timed test step with two equal halves and duplicates per-cell setup/teardown. It is a bound under those assumptions, with no class-level partition claimed. [Replay program](simulate.py), [per-run estimates](simulation.json)

| Estimated scenario | 8 slots | 15 slots | 20 slots | 40 slots | 80 slots | Runner-min |
|---|---:|---:|---:|---:|---:|---:|
| Current, cap 1 | 54.4 | 43.6 | 40.9 | 36.7 | 36.7 | 301.7 |
| Cap 2 | 50.4 | 40.3 | 37.7 | 33.3 | 32.3 | 301.7 |
| Cap 2 with duration-aware order | 44.9 | 32.3 | 32.3 | 32.3 | 32.3 | 301.7 |
| Cap 5 | 49.6 | 40.3 | 37.7 | 33.3 | 32.3 | 301.7 |
| Python/ODBC start after their own H2 | 50.6 | 40.6 | 38.0 | 36.7 | 36.7 | 301.7 |
| Deduplicate H2 XA and common test | 54.4 | 43.5 | 40.9 | 36.6 | 36.6 | 301.2 |
| Reuse server JAR in full-run Main clients | 52.5 | 42.9 | 40.4 | 36.7 | 36.7 | 284.3 |
| Split Java producer, retain verify before H2 | 54.2 | 41.8 | 39.2 | 34.9 | 34.9 | 301.9 |
| Idealized Oracle shards + cap 2 | 49.4 | 34.9 | 32.4 | 27.5 | 27.1 | 311.6 |

All durations are minutes, and every row is an estimate. The paired cap-two change saves about **3–4 minutes** at 8–40 slots in this model, with the same runner consumption on a successful run. At eight slots the absolute replay is slower than the historical push baseline. At 20 slots current replay is faster than the 46.2-minute measured closest-run median because replay excludes external queueing. Compare changes within each simulated column. None represents an experiment on the optimized workflow. Splitting the Java producer could deliver the first completed JDBC H2 job about 0.2–1.7 minutes earlier in replay, with about 0.2 runner-minutes added on successful runs. The extra artifact handoff and potentially wasted image build on Java verification failure make it a follow-up. Adding slots beyond 20 mainly trades scheduling delay for idle capacity once Oracle dominates. A single strictly sequential runner would take at least the existing 301.7 runner-minutes plus launch waits and is irrelevant to the present topology.

## Coverage equivalence

For the matrix cap change, the expected before/after test invocation inventory matches exactly. Each cell uses the same JDK, command, test class/method selection, profile, image inputs and DB bootstrap. Only matrix slot availability changes. Preserve current fail-fast behavior within each matrix and propagation into Main CI Result. Across the rest of Main CI preserve eight JDBC H2 combinations, 28 ordinary JDBC engine/JDK cells, the five explicit non-DB2 JDBC mTLS jobs, four DB2 cells with the embedded mTLS cases already counted in those 28, all XA and topology coverage, seven Python DB cells and six native DB jobs, with the paired MariaDB/MySQL native cases. Preserve standalone clients, packaging, publisher checks and all CSV fixtures. Failure/cancellation can change which scheduled repetitions finish under the existing matrix fail-fast. Validate that a failure still fails the aggregate.

Cancellation preserves selections on the latest qualifying PR run. H2 XA dedup requires equal observed positive invocations by parameter, with the explicit proof gate retained. gRPC commons dedup is a separate candidate because the extra execution sometimes produces the first meaningful test result. Shared JAR and own-client-gate variants require independent proof and are excluded from the initial changes.
