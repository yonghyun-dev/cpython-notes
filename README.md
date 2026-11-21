# cpython-notes

CPython의 실행 방식과 객체·메모리 관리, 스레드 실행 제약을 공부하는 폴더.

## 학습 순서

### 1. [Python Interpreter](01-python-interpreter/)

목표: Python 소스 코드가 CPython에서 실행되는 과정을 이해한다.

- Python 언어와 CPython 구현의 차이
- 소스 코드 → 파싱·AST → 바이트코드 컴파일 → 인터프리터 실행
- 코드 객체와 실행 프레임의 역할
- `dis`로 간단한 함수의 바이트코드 관찰하기

강의 구성:

1. [실행 기초](01-python-interpreter/01-execution-basics.ipynb)
2. [토큰과 AST](01-python-interpreter/02-tokens-and-ast.ipynb)
3. [코드 객체와 바이트코드](01-python-interpreter/03-code-objects-and-bytecode.ipynb)
4. [실행 프레임](01-python-interpreter/04-execution-frames.ipynb)

확인 질문: “인터프리터 언어인 Python에도 컴파일 과정이 있는 이유는?”

### 2. [Reference Counting](02-reference-counting/)

목표: Python 객체가 언제 해제되는지 이해한다.

- 이름과 객체, 참조의 관계
- 참조가 늘어나거나 줄어드는 시점
- `del`로 이름을 지우는 것과 객체 해제의 차이
- `sys.getrefcount()`로 관찰할 때 생기는 임시 참조

강의 구성:

1. [이름과 객체, 참조](02-reference-counting/01-names-objects-and-references.ipynb)
2. 참조가 늘고 줄어드는 순간
3. 마지막 참조와 객체 해제
4. CPython 내부의 참조 소유권

확인 질문: “같은 객체를 가리키는 이름 두 개 중 하나를 지우면 객체도 해제될까?”

### 3. [Garbage Collection](03-garbage-collection/)

목표: 참조 카운팅만으로 해결할 수 없는 순환 참조를 이해한다.

- 자기 자신을 참조하는 객체와 서로 참조하는 객체
- 외부에서 도달할 수 없는 객체에도 참조가 남는 이유
- 순환 참조 수집과 참조 카운팅의 역할 구분
- `gc.collect()`와 `weakref`로 객체 수명 관찰하기

확인 질문: “아무도 사용하지 않는 객체의 참조 카운트가 0이 아닐 수 있는 이유는?”

### 4. [메모리 관리](04-memory-management/)

목표: Python 객체의 메모리 할당·해제 과정을 이해한다.

- 객체 생성부터 해제까지의 흐름
- Python 메모리 관리자와 할당자의 역할
- `pymalloc`의 arena·pool·block 구조
- 객체 해제와 운영체제로의 메모리 반환 구분
- `sys.getsizeof()`와 `tracemalloc`의 관찰 범위

확인 질문: “객체를 많이 지워도 프로세스의 메모리 사용량이 바로 줄지 않을 수 있는 이유는?”

### 5. [GIL](05-gil/)

목표: CPython에서 여러 스레드가 Python 코드를 실행할 때의 제약을 이해한다.

- GIL의 역할과 객체·참조 카운트 보호의 관계
- 동시성과 병렬성의 차이
- CPU 작업과 I/O 대기에서 스레드의 동작 차이
- 스레드와 프로세스의 차이
- GIL이 있어도 공유 데이터에 동기화가 필요한 이유

확인 질문: “CPU 연산을 여러 스레드로 나눠도 빨라지지 않을 수 있는 이유는?”

## 공부 방식

각 주제는 **개념 정리 → 짧은 실행 예제 → 결과 해석 → 확인 질문** 순서로 공부한다.
학습 자료는 설명과 실행 가능한 코드 셀을 함께 담은 Jupyter Notebook(`.ipynb`)으로 작성한다.
실험할 때는 Python 버전과 구현을 함께 기록한다. 현재 로컬 `python3` 버전은 3.10.12다.

CPython의 구현 세부 사항과 Python 언어 차원의 보장을 구분한다.
최신 버전에서는 GC·메모리 할당 방식에 차이가 있을 수 있으며,
GIL을 비활성화할 수 있는 free-threaded 빌드도 별도로 구분해서 공부한다.

## 공식 참고 자료

- [Python 실행 모델](https://docs.python.org/3/reference/executionmodel.html)
- [dis — 바이트코드 분석](https://docs.python.org/3/library/dis.html)
- [데이터 모델과 객체 수명](https://docs.python.org/3/reference/datamodel.html)
- [gc — 순환 참조 수집](https://docs.python.org/3/library/gc.html)
- [CPython 메모리 관리](https://docs.python.org/3/c-api/memory.html)
- [threading — 스레드와 GIL](https://docs.python.org/3/library/threading.html)
