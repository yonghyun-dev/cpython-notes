# cpython-notes

## 학습 순서

### 1. [Python Interpreter](01-python-interpreter/)

- Python 언어와 CPython 구현의 차이
- 소스 코드 → 파싱·AST → 바이트코드 컴파일 → 인터프리터 실행
- 코드 객체와 실행 프레임의 역할
- `dis`로 간단한 함수의 바이트코드 관찰하기

강의 구성:

1. [실행 기초](01-python-interpreter/01-execution-basics.ipynb)
2. [토큰과 AST](01-python-interpreter/02-tokens-and-ast.ipynb)
3. [코드 객체와 바이트코드](01-python-interpreter/03-code-objects-and-bytecode.ipynb)
4. [실행 프레임](01-python-interpreter/04-execution-frames.ipynb)

### 2. [Reference Counting](02-reference-counting/)

- 이름과 객체, 참조의 관계
- 대입·함수 호출·컨테이너 연산에 따른 참조 수 변화
- `del`로 이름을 지우는 것과 객체 해제의 차이
- `sys.getrefcount()`로 관찰할 때 생기는 임시 참조

강의 구성:

1. [이름과 객체, 참조](02-reference-counting/01-names-objects-and-references.ipynb)
2. [참조 수의 변화](02-reference-counting/02-reference-count-changes.ipynb)
3. [마지막 참조와 객체 해제](02-reference-counting/03-last-reference-and-deallocation.ipynb)
4. [CPython 내부의 참조 소유권](02-reference-counting/04-reference-ownership.ipynb)

### 3. [순환 참조와 가비지 컬렉션](03-garbage-collection/)

- 자기 자신을 참조하는 객체와 서로 참조하는 객체
- 참조 수와 도달 가능성, 순환 참조 수집의 원리
- CPython 3.10의 세대별 GC와 자동·명시적 수집
- 캐시·콜백이 객체를 유지하는 참조 경로
- 약한 참조 매핑의 활용과 외부 자원 정리

강의 구성:

1. [순환 참조와 참조 카운팅의 한계](03-garbage-collection/01-reference-cycles.ipynb)
2. [순환 참조 수집의 원리](03-garbage-collection/02-cycle-collection.ipynb)
3. [세대별 GC와 수집 시점](03-garbage-collection/03-generational-gc.ipynb)
4. [객체를 붙잡는 참조와 약한 참조](03-garbage-collection/04-retention-and-weak-references.ipynb)

### 4. [메모리 관리](04-memory-management/)

- 객체 생성부터 해제까지의 흐름
- Python 메모리 관리자와 할당자의 역할
- `pymalloc`의 arena·pool·block 구조
- 객체 해제와 운영체제로의 메모리 반환 구분
- `sys.getsizeof()`와 `tracemalloc`의 관찰 범위

강의 구성:

1. [객체 해제와 메모리 반환](04-memory-management/01-object-lifetime-and-memory.ipynb)
2. [pymalloc과 메모리 재사용](04-memory-management/02-pymalloc-and-reuse.ipynb)
3. [객체 크기 측정의 범위](04-memory-management/03-object-size-and-sharing.ipynb)
4. [tracemalloc을 이용한 메모리 할당 추적](04-memory-management/04-tracemalloc.ipynb)

### 5. [GIL](05-gil/)

- GIL의 역할과 객체·참조 카운트 보호의 관계
- 동시성과 병렬성의 차이
- CPU 작업과 I/O 대기에서 스레드의 동작 차이
- 스레드와 프로세스의 차이
- GIL이 있어도 공유 데이터에 동기화가 필요한 이유

강의 구성:

1. [GIL과 스레드 실행](05-gil/01-gil-and-thread-execution.ipynb)
2. [CPU 작업과 I/O 대기](05-gil/02-cpu-work-and-io-waiting.ipynb)
3. [프로세스를 통한 병렬 실행](05-gil/03-process-parallelism.ipynb)
4. [GIL과 공유 데이터 보호](05-gil/04-gil-and-shared-state.ipynb)

## 공식 참고 자료

- [Python 실행 모델](https://docs.python.org/3/reference/executionmodel.html)
- [dis — 바이트코드 분석](https://docs.python.org/3/library/dis.html)
- [데이터 모델과 객체 수명](https://docs.python.org/3/reference/datamodel.html)
- [gc — 순환 참조 수집](https://docs.python.org/3/library/gc.html)
- [CPython 메모리 관리](https://docs.python.org/3/c-api/memory.html)
- [threading — 스레드와 GIL](https://docs.python.org/3/library/threading.html)
