"""5-3강의 프로세스 실습. 표준 출력에는 결과 JSON만 기록한다."""

import argparse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import json
import multiprocessing as mp
import os
import threading
import time


def cpu_work(seed, rounds):
    total = 0
    for index in range(rounds):
        total += (index + seed) % 97
    return total


def run_task(argument):
    seed, rounds = argument
    return cpu_work(seed, rounds), os.getpid()


def run_tasks(mode, arguments, workers, context):
    if mode == "sequential":
        return [run_task(argument) for argument in arguments]
    if mode == "threads":
        with ThreadPoolExecutor(max_workers=workers) as executor:
            return list(executor.map(run_task, arguments))
    with ProcessPoolExecutor(max_workers=workers, mp_context=context) as executor:
        return list(executor.map(run_task, arguments, chunksize=1))


def benchmark(rounds, tasks, workers, repeats):
    context = mp.get_context("spawn")
    arguments = tuple((seed, rounds) for seed in range(tasks))
    modes = ("sequential", "threads", "processes")
    samples = {mode: {"seconds": [], "pids": []} for mode in modes}
    expected = None
    parent_pid = os.getpid()
    cpu_work(0, min(rounds, 10_000))

    for repeat in range(repeats):
        offset = repeat % len(modes)
        order = modes[offset:] + modes[:offset]
        for mode in order:
            started = time.perf_counter()
            records = run_tasks(mode, arguments, workers, context)
            elapsed = time.perf_counter() - started
            values = [value for value, _ in records]
            pids = sorted({pid for _, pid in records})
            if expected is None:
                expected = values
            assert values == expected, "실행 방식 또는 회차에 따라 계산 결과가 달라졌습니다."
            if mode == "processes":
                assert all(pid != parent_pid for pid in pids)
            else:
                assert pids == [parent_pid]
            samples[mode]["seconds"].append(elapsed)
            samples[mode]["pids"].append(pids)

    return {
        "parent_pid": parent_pid,
        "start_method": context.get_start_method(),
        "rounds": rounds,
        "tasks": tasks,
        "workers": workers,
        "repeats": repeats,
        "samples": samples,
        "results_match": True,
    }


def append_in_child(items):
    items.append("자식에서 추가")
    return {"pid": os.getpid(), "items": items}


def observe_memory():
    context = mp.get_context("spawn")
    original = ["부모 데이터"]
    with ProcessPoolExecutor(max_workers=1, mp_context=context) as executor:
        child = executor.submit(append_in_child, original).result()
    assert original == ["부모 데이터"]
    assert child["items"] == ["부모 데이터", "자식에서 추가"]
    assert child["pid"] != os.getpid()
    return {
        "parent_pid": os.getpid(),
        "parent_items": original,
        "child_pid": child["pid"],
        "returned_items": child["items"],
    }


def main():
    parser = argparse.ArgumentParser(description="5-3강: 프로세스 실행 실습")
    subparsers = parser.add_subparsers(dest="command", required=True)
    benchmark_parser = subparsers.add_parser("benchmark", help="실행 방식별 경과 시간 비교")
    benchmark_parser.add_argument("--rounds", type=int, default=5_000_000)
    benchmark_parser.add_argument("--tasks", type=int, default=4)
    benchmark_parser.add_argument("--workers", type=int, default=4)
    benchmark_parser.add_argument("--repeats", type=int, default=3)
    subparsers.add_parser("memory", help="부모와 자식의 리스트 변경 결과 비교")
    args = parser.parse_args()

    if args.command == "benchmark":
        if min(args.rounds, args.tasks, args.workers, args.repeats) <= 0:
            parser.error("반복 횟수, 작업 수, 작업자 수, 측정 횟수는 양수여야 합니다.")
        report = benchmark(args.rounds, args.tasks, args.workers, args.repeats)
    else:
        report = observe_memory()

    remaining_children = [child.pid for child in mp.active_children()]
    assert not remaining_children, "작업 프로세스가 남아 있습니다."
    assert threading.active_count() == 1, "작업 스레드가 남아 있습니다."
    report["remaining_children"] = remaining_children
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
