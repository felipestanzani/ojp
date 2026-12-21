"""Replay successful Main CI job durations. No project jobs are executed."""

import csv
import gzip
import json
import statistics
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
SUMMARY = json.loads((ROOT / "timing-summary.json").read_text())
REFERENCE = SUMMARY["push_reference_ids"]
COMPARISON = SUMMARY["push_comparison_ids"]
BASE_GRAPH = json.loads((ROOT / "workflow-graph.json").read_text())["main.yml"]["jobs"]
JOBS = list(csv.DictReader((ROOT / "timing-jobs.tsv").open(), delimiter="\t"))
with gzip.open(ROOT / "timing-steps.tsv.gz", "rt") as step_file:
    STEPS = list(csv.DictReader(step_file, delimiter="\t"))
STEP_SECONDS = {
    (r["job_id"], r["step"]): int(r["step_seconds"])
    for r in STEPS if r["conclusion"] == "success" and r["step_seconds"]
}
MULTINODE = {"multinode-test", "multinode-xa-test"}
PYTHON_CLIENTS = {"python-h2-l1", "python-postgres-test", "python-database-test"}
JAVA_OBS = "Build & Test (H2 - Fast Fail-Fast)"


def job_type(name):
    if name == "detect-changes / select":
        return "detect-changes"
    if name.startswith("C++ ODBC database integration ("):
        return "cpp-odbc-other-databases"
    for key, details in BASE_GRAPH.items():
        prefix = details.get("name", key).split("${{")[0].split(" (JDK ")[0].split(" (Run ")[0]
        if name.startswith(prefix) and (key != "python-database-test" or not name.endswith("PostgreSQL")):
            return key
    raise ValueError(name)


def observed(run_id):
    rows = [r for r in JOBS if int(r["run_id"]) == run_id and r["runner_seconds"]]
    assert len(rows) == 79
    return {
        r["job"]: (job_type(r["job"]), int(r["runner_seconds"]), r["job_id"])
        for r in rows
    }


def replay(run_id, slots, matrix_cap=1, longest_first=False, own_gate=False,
           trim_xa=False, shared_clients=False, oracle_shards=False, trim_grpc=False,
           image_after_build=False):
    jobs = observed(run_id)
    graph = {k: set(v.get("needs", [])) for k, v in BASE_GRAPH.items()}
    h2_gate = "h2-integration-gate"
    if own_gate:
        for key, deps in graph.items():
            if h2_gate not in deps or key in {"main-ci-result", "notify-integration"}:
                continue
            if key.startswith("python-"):
                deps.remove(h2_gate)
                deps.add("python-h2-l1")
            elif key.startswith("cpp-"):
                deps.remove(h2_gate)
                deps.add("cpp-odbc-test")
    for name, (group, seconds, job_id) in list(jobs.items()):
        def step(step_name):
            return STEP_SECONDS.get((job_id, step_name), 0)

        if image_after_build and group == "java-verify":
            # Replay source preparation through the end of install, keeping
            # verify mandatory. Model transfer of the reactor workspace at 8 s.
            names = ("Set up job", "Git checkout", "Test Maven mirror configuration",
                     "Set up JDK 25", "Configure Maven mirror for trusted code",
                     "Install selected reactor and dependencies")
            verify_ready = sum(step(label) for label in names)
            jobs["Java prepare (modeled)"] = "java-prepare", verify_ready + 4, job_id
            jobs[name] = group, seconds - verify_ready + 8, job_id
            graph["java-prepare"] = set(graph[group])
            graph[group] = {"java-prepare"}
            graph["build-ojp-image"].remove("java-verify")
            graph["build-ojp-image"].add("java-prepare")
        if trim_xa and group == "build-test":
            jobs[name] = group, seconds - step("Verify JDBC H2 L9 XA coverage") + 1, job_id
        if trim_grpc and group == "build-jdbc":
            jobs[name] = group, seconds - step("Test ojp-grpc-commons"), job_id
        if shared_clients and (group in PYTHON_CLIENTS or group in {"dotnet-crud-test", "ruby-dbi-test"}):
            # Upper-bound scenario. A versioned JAR plus its verified dependencies
            # replaces the server build, with 8 s for download, unpack and checks.
            jobs[name] = group, seconds - step("Build OJP server") + 8, job_id
            graph[group].add("java-verify")
        if oracle_shards and group == "oracle-test":
            # Sensitivity only. 50/50 test split with full isolated setup and
            # teardown in both jobs, including duplicate pull and restore.
            suite = step("Test (ojp-jdbc-driver) with Oracle enabled")
            setup = seconds - suite
            jobs[name] = group, setup + suite // 2, job_id
            jobs[name + " shard 2"] = group, setup + math_ceil_half(suite), job_id

    pending = set(jobs)
    active = {}
    done = {}
    # First launch begins after one small provisioning allowance. The scheduler
    # separately models dependencies and slot contention with no external queue.
    delay = 7
    now = delay
    while pending or active:
        for name, end in list(active.items()):
            if end <= now:
                done[name] = end
                del active[name]
        running = Counter(jobs[n][0] for n in active)
        unfinished = Counter(jobs[n][0] for n in pending | active.keys())

        def eligible_at(name):
            deps = graph[jobs[name][0]]
            if any(unfinished[d] for d in deps):
                return None
            return delay + max((t for n, t in done.items() if jobs[n][0] in deps), default=0)

        ready_times = {name: eligible_at(name) for name in pending}
        ready = [name for name, start in ready_times.items() if start is not None and start <= now]
        ready.sort(key=lambda name: (
            0 if longest_first and jobs[name][0] in MULTINODE | {"oracle-test"} else 1,
            -jobs[name][1] if longest_first else ready_times[name],
            list(jobs).index(name),
        ))
        for name in ready:
            if len(active) == slots:
                break
            group, elapsed, _ = jobs[name]
            if group in MULTINODE and running[group] >= matrix_cap:
                continue
            pending.remove(name)
            active[name] = now + max(1, elapsed)
            running[group] += 1
        if pending or active:
            future = list(active.values())
            future.extend(t for t in ready_times.values() if t is not None and t > now)
            if not future:
                raise RuntimeError("Unresolvable dependencies")
            now = min(future)
    return {
        "span_s": max(done.values()),
        "runner_s": sum(elapsed for _, elapsed, _ in jobs.values()),
        "h2_gate_s": done["Selected H2 Integration Tests Passed"],
        "first_h2_job_s": min(t for n, t in done.items() if n.startswith(JAVA_OBS)),
    }


def math_ceil_half(value):
    return (value + 1) // 2


def main():
    alternatives = {
        "current": {},
        "matrix_cap_2": {"matrix_cap": 2},
        "matrix_cap_2_priority": {"matrix_cap": 2, "longest_first": True},
        "matrix_cap_5": {"matrix_cap": 5},
        "client_own_H2_gate": {"own_gate": True},
        "dedup_H2_XA_and_commons": {"trim_xa": True, "trim_grpc": True},
        "shared_clients_only_on_full_runs": {"shared_clients": True},
        "image_after_build_keep_verify_gate": {"image_after_build": True},
        "idealized_Oracle_shards_with_cap_2": {"matrix_cap": 2, "oracle_shards": True},
    }
    result = {}
    for slots in [8, 15, 20, 40, 80]:
        result[slots] = {}
        for name, opts in alternatives.items():
            samples = {str(run): replay(run, slots, **opts) for run in COMPARISON}
            result[slots][name] = {
                "current_revision_like_median": {k: statistics.median(samples[str(r)][k] for r in REFERENCE)
                                                 for k in next(iter(samples.values()))},
                "five_push_median": {k: statistics.median(s[k] for s in samples.values())
                                     for k in next(iter(samples.values()))},
                "per_run": samples,
            }
    (ROOT / "simulation.json").write_text(json.dumps(result, indent=2) + "\n")
    for slots, scenarios in result.items():
        print(slots, [(k, round(v["current_revision_like_median"]["span_s"] / 60, 2),
                       round(v["current_revision_like_median"]["runner_s"] / 60, 2))
                      for k, v in scenarios.items()])


if __name__ == "__main__":
    main()
