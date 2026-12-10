"""5-3강: 자식 프로세스의 리스트 변경이 부모에게 미치는 영향을 확인한다."""

from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import os


def append_in_child(items):
    print("자식 PID:", os.getpid())
    items.append("자식에서 추가")
    return items


if __name__ == "__main__":
    original = ["부모 데이터"]
    context = mp.get_context("spawn")

    with ProcessPoolExecutor(max_workers=1, mp_context=context) as executor:
        future = executor.submit(append_in_child, original)
        returned = future.result()

    print("부모 PID:", os.getpid())
    print("부모의 원래 리스트:", original)
    print("자식에서 반환한 리스트:", returned)
    assert original == ["부모 데이터"]
    assert returned == ["부모 데이터", "자식에서 추가"]
