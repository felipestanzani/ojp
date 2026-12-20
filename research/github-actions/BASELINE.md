# Historical baseline

The public Actions API supplied runs, attempts, jobs, step timestamps, artifact metadata and cache metadata. The configured GitHub CLI token was invalid, so the audit used unauthenticated read-only REST. Job/run log archives returned HTTP 403 and report archive download returned HTTP 401. The visible artifact metadata included client reports, Docker build records and archives. It did not establish per-invocation JDBC Surefire or Failsafe outcomes. The finest reliable upstream measurement is usually a named step. Existing local Surefire XML came from the unpinned workspace. [GitHub jobs API](https://docs.github.com/en/rest/actions/workflow-jobs)

## Successful Main CI pushes

Five full first-attempt successes from December 13–18, 2026 had the shared-image and JDBC-artifact architecture. The three older runs predate the separate LOB-release-server step and some ODBC wiring differs. The two latest approximate current shape most closely. Run 50404481376 matches the exact upstream SHA.

| Cohort | n | Median wall | p90 wall | Median runner-minutes | p90 runner-minutes |
|---|---:|---:|---:|---:|---:|
| Full successful pushes | 5 | 43:08 | 50:55 | 300.5 | 349.3 |
| Closest full successful pushes | 2 | 46:14 | 49:19 | 301.7 | 302.8 |
| Exact revision push | 1 | 43:08 | — | 302.8 | — |

Wall time runs from workflow creation to last runner job completion on a complete first attempt. Runner-minutes sum runner-bound execution including setup and teardown. The separate job creation → start interval has a median 1:22 and p90 12:03 across 395 jobs. Its max was 27:36. It can include matrix and capacity waits after job creation. Earlier dependency waiting is excluded from that interval. Observed peak concurrency was 15–20 jobs, median 20. P90 uses nearest rank, so n ≤ 9 yields the sample maximum. [Dec 18](https://github.com/Open-J-Proxy/ojp/actions/runs/50404481376), [Dec 17](https://github.com/Open-J-Proxy/ojp/actions/runs/50176593780), [Dec 15](https://github.com/Open-J-Proxy/ojp/actions/runs/49656794854), [Dec 14](https://github.com/Open-J-Proxy/ojp/actions/runs/49356520431), [Dec 13](https://github.com/Open-J-Proxy/ojp/actions/runs/49161669699)

The earliest sampled **product test** completed at median 2:15. That metric looks at the first completed gRPC commons, Ruby, .NET, Python or ODBC test step, while the mirror configuration check completed at median 0:15. Java verify finished at median 5:39, the first JDBC H2 Surefire step at 10:15, and the complete H2 gate at 12:00. On the exact reference push those three values were 3:47, 9:51 and 12:00.

| Measured job or step | Full push median and breakdown |
|---|---|
| Java verify | 5:29 runner. Checkout 3 s, Java setup plus cache 3 s, install 3:22 and selected verify 1:56. Maven dependency resolution/compile/package/test subphases are bundled. |
| Shared image | 4:03 runner. Driver cache step 1 s, driver download/resolve 54 s, slim build 58 s, full build 23 s and variant check 50 s. |
| Shared JDBC prep | 1:59 runner across 20 cells. First reactor build 62 s, separate common test 13 s when run. |
| JDBC H2 | 2:03 runner across 40 cells. Main Surefire 1:16 and XA follow-up 4 s. Image download 3 s slim or 5 s full, load 2 s, restore JDBC archive 2 s. |
| Oracle JDBC | 18:09 runner across 20 cells, 15:33 Surefire, 1:29 combined container initialization. |
| DB2 JDBC | 5:15 runner, 3:09 combined DB pull/start/readiness, broad Surefire 1:20, plus the ordered DB2 scenario steps. |
| PostgreSQL JDBC | 4:08 runner, combined DB start/initialize 11 s, broad Surefire 2:56, plus explicit scenario steps. |
| Other JDBC engines | MariaDB 1:53, MySQL 1:57, CockroachDB and SQL Server 2:10 runner. SQL Server Testcontainers startup is inside its Surefire step. |
| Native/Python longer groups | Native Oracle 5:56, native DB2 6:13 and Python DB2 4:37 runner. Native preparation and test work share a harness step. |
| Reporting | Main CI Result 3 s per job. Individual log/report, artifact upload and cleanup timings are available in the step data. |

Run 50687684203 artifact metadata showed roughly 112 MB slim, 163 MB full, 47 MB JAR and 32–33 MB per JDBC archive, in decimal MB. Upload medians were 3 s per image. Full H2 image download peaked at 36 s. Cache metadata showed recent use of Maven and wrapper keys with example sizes 3.6 MB and 9.1 MB. Per-run cache hit rate, separately timed dependency downloads, cache restore/save split and net savings remain unknown. [Artifacts](https://github.com/Open-J-Proxy/ojp/actions/runs/50687684203), [cache metadata](https://api.github.com/repos/Open-J-Proxy/ojp/actions/caches?per_page=3)

## Pull requests, reruns and other workflows

The latest 65 Main CI run records included seven successful PRs, all reruns, 34 failed PRs, one cancellation and ten requiring approval. Partial reruns can retain predecessor results and include unrelated waits. A successful fresh PR wall median and p90 are unavailable for this slice. First-attempt records visible in the first page for PR 50687684203 show 79 jobs and a 39:57 runner-job span with failures. Rerun pagination for this run was incomplete. A separate failed PR completed in 4:18 and 19.3 runner-min, and one cancelled PR in 0:29 and 0.4 runner-min. [Rerun](https://github.com/Open-J-Proxy/ojp/actions/runs/50687684203), [failed PR](https://github.com/Open-J-Proxy/ojp/actions/runs/50693135249), [cancelled PR](https://github.com/Open-J-Proxy/ojp/actions/runs/49144442326)

| Workflow | Retrieved timing sample |
|---|---|
| Dart H2 | Two successful PRs and one successful push. Wall median 2:50 and max 2:52, median runner 2:28. |
| PHP H2 | Two successful PRs and one successful push. Wall median 2:21 and max 3:11, median runner 2:02. |
| Go H2 | Success PR 3:11 wall/2:51 runner and success push 3:42 wall/3:07 runner. A failed PR took 1:41 wall. |
| Node client | Retrieved first-attempt failures on PR 6:57 and push 10:01 wall. A second sampled PR failed on rerun. The feed includes successful reruns without a comparable fresh successful timed sample here. |
| ODBC packaging and release | Sampled PR packaging failed. Successful manual Release ODBC final rerun had observed runner-job span 17:20 and 14.6 runner-min. |
| Meterian | Sampled failed push and nightly runs took 2:40 and 2:13 wall. |
| Maven/Docker release and base mirror | Successful manual release 12:24 wall/12.1 runner-min, failed release 33:59 wall. Scheduled image mirror success 0:16 wall. Standalone Docker build returned no executions in the queried slice. |

[Timing rollups](timing-summary.json) record source run IDs, attempt completeness, durations and metadata. [Job table](timing-jobs.tsv) and [compressed step table](timing-steps.tsv.gz) contain timestamps in UTC. The workflow span of incomplete/partial attempts is absent. The external framework repository is outside the Main CI baseline.
