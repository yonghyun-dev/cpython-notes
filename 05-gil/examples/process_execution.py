"""5-3강: 같은 계산 네 개를 별도 프로세스에서 실행한다."""

from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import time


CPU_ROUNDS = 5_000_000


def cpu_work(seed):
    total = 0
    for index in range(CPU_ROUNDS):
        total += (index + seed) % 97
    return total


if __name__ == "__main__":
    arguments = [0, 1, 2, 3]
    context = mp.get_context("spawn")

    started = time.perf_counter()
    # 별도 프로세스에 계산을 분배하고 입력 순서대로 결과 수집
    with ProcessPoolExecutor(max_workers=4, mp_context=context) as executor:
        process_results = list(executor.map(cpu_work, arguments))
    process_seconds = time.perf_counter() - started

    print("프로세스 실행 결과:", process_results)
    print(f"프로세스 실행 시간: {process_seconds:.4f}초")
