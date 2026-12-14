"""5-3강: 자식 프로세스의 리스트 변경이 부모에게 미치는 영향을 확인한다."""

from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import os


def append_in_child(items):
    print("자식 PID:", os.getpid())
    items.append("자식에서 추가")
    return items


# .py 파일로 실행
# 자식의 프로세스 중복 생성 방지
if __name__ == "__main__":
    original = ["부모 데이터"]
    context = mp.get_context("spawn")  # 새 인터프리터로 자식 시작

    with ProcessPoolExecutor(
        max_workers=1,       # 작업 프로세스 최대 1개
        mp_context=context,  # 프로세스 생성 방식
    ) as executor:
        future = executor.submit(append_in_child, original)  # 자식에 작업 제출
        returned = future.result()  # 완료 대기 후 반환값 받기

    print("부모 PID:", os.getpid())
    print("부모의 원래 리스트:", original)
    print("자식에서 반환한 리스트:", returned)
    assert original == ["부모 데이터"]
    assert returned == ["부모 데이터", "자식에서 추가"]
