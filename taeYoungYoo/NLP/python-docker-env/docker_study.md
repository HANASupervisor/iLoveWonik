# Docker 기초 실습 정리

## 1. Docker 전체 흐름

Docker의 기본 흐름은 다음과 같다.

### 다른 사람이 만든 이미지를 그대로 사용하는 경우

```text
Docker Hub
   ↓ docker search
Image 검색
   ↓ docker pull
Image 다운로드
   ↓ docker run
Container 생성 + 실행
```

예:

```bash
docker search nginx
docker pull nginx
docker run nginx
```

---

### 내가 직접 이미지를 만드는 경우

```text
Docker Hub
   ↓ docker pull
Base Image
   ↓
Dockerfile
   ↓ docker build
Custom Image
   ↓ docker run
Container
```

이번 실습에서는:

```text
python:3.10-slim
       ↓
   Dockerfile
       ↓
docker build
       ↓
python-study Image
       ↓
docker run
       ↓
python-test Container
       ↓
python app.py 실행
```

---

# 2. 프로젝트 폴더 생성

```bash
mkdir python-docker-env
cd python-docker-env
```

최종 프로젝트 구조:

```text
python-docker-env/
├── Dockerfile
├── requirements.txt
├── app.py
└── docker_study.md
```

---

# 3. requirements.txt 작성

```bash
echo -e "pandas\nmatplotlib" > requirements.txt
```

확인:

```bash
cat requirements.txt
```

결과:

```text
pandas
matplotlib
```

## 역할

Container 내부에 설치할 Python 라이브러리를 정의한다.

```text
requirements.txt
      ↓
pip install
      ↓
pandas
matplotlib
```

---

# 4. app.py 작성

```python
import pandas as pd
import matplotlib

print("Python 분석 환경 실행완료!")
print("pandas version :", pd.__version__)
print("matplotlib version :", matplotlib.__version__)
```

## 역할

Container가 실행되었을 때 실제로 실행할 Python 프로그램이다.

---

# 5. Dockerfile 작성

```Dockerfile
FROM python:3.10-slim

WORKDIR /workspace

COPY requirements.txt .

RUN pip install --upgrade pip && pip install -r requirements.txt

COPY app.py .

CMD ["python", "app.py"]
```

---

# 6. Dockerfile 명령어 설명

## FROM

```Dockerfile
FROM python:3.10-slim
```

이미지를 만들 때 기반으로 사용할 Base Image를 지정한다.

이번에는 Python 3.10 환경이 포함된 이미지를 사용한다.

```text
python:3.10-slim
=
Python 3.10
+
경량 Linux 환경
```

---

## WORKDIR

```Dockerfile
WORKDIR /workspace
```

Container 내부의 작업 디렉토리를 `/workspace`로 지정한다.

이후 Dockerfile 명령은 기본적으로 `/workspace`를 기준으로 실행된다.

---

## COPY

```Dockerfile
COPY requirements.txt .
```

현재 PC의 `requirements.txt`를 Image 내부로 복사한다.

```text
Host PC

requirements.txt
      ↓ COPY
Container Image

/workspace/requirements.txt
```

`.`은 현재 `WORKDIR`을 의미한다.

---

## RUN

```Dockerfile
RUN pip install --upgrade pip && pip install -r requirements.txt
```

Image를 만드는 과정에서 실행할 명령이다.

이번에는:

```text
pip 업그레이드
      +
requirements.txt 라이브러리 설치
```

를 수행한다.

---

## COPY app.py

```Dockerfile
COPY app.py .
```

Host PC의 `app.py`를 Container Image 내부 `/workspace`에 복사한다.

---

## CMD

```Dockerfile
CMD ["python", "app.py"]
```

Container가 시작될 때 기본적으로 실행할 명령이다.

즉 Container 실행 시:

```bash
python app.py
```

가 자동으로 실행된다.

---

# 7. Docker Hub에서 Image 검색

```bash
docker search python
```

## 역할

Docker Hub에서 Python 관련 Image를 검색한다.

다른 예:

```bash
docker search nginx
docker search mysql
docker search redis
docker search hello-world
```

---

# 8. Base Image 다운로드

```bash
docker pull python:3.10-slim
```

## 역할

Docker Hub에서 Image를 내 PC로 다운로드한다.

```text
Docker Hub
    ↓ docker pull
Local Docker Image
```

Dockerfile에:

```Dockerfile
FROM python:3.10-slim
```

이 작성되어 있으면 `docker build` 시 로컬에 해당 Image가 없을 경우 Docker가 자동으로 다운로드하기도 한다.

따라서 `docker pull`을 항상 직접 실행해야 하는 것은 아니다.

---

# 9. 로컬 Image 확인

```bash
docker images
```

또는:

```bash
docker image ls
```

## 역할

현재 PC에 저장된 Docker Image 목록을 확인한다.

예:

```text
REPOSITORY      TAG
python          3.10-slim
hello-world     latest
```

---

# 10. Docker Image 생성

```bash
docker build -t python-study .
```

## 역할

현재 폴더의 Dockerfile을 사용해서 새로운 Docker Image를 만든다.

각 부분:

```text
docker build
→ Image 생성

-t python-study
→ Image 이름 지정

.
→ 현재 디렉토리를 Build Context로 지정
```

즉:

```bash
docker build -t python-study .
```

의 의미는:

```text
현재 폴더의 Dockerfile과 파일들을 사용해서
python-study라는 이름의 Image를 만들어라.
```

---

## 주의: 마지막 `.` 필요

잘못된 명령:

```bash
docker build -t python-study
```

오류:

```text
requires 1 argument
```

정상:

```bash
docker build -t python-study .
```

`.`은 현재 디렉토리를 의미한다.

---

# 11. 생성된 Image 확인

```bash
docker images
```

예:

```text
REPOSITORY      TAG
python-study    latest
python          3.10-slim
```

여기서:

```text
python-study
```

는 Dockerfile을 이용해 직접 만든 Custom Image이다.

---

# 12. Container 생성 + 실행

```bash
docker run -it --name python-test python-study
```

## 역할

`python-study` Image를 기반으로 새로운 Container를 생성하고 실행한다.

각 옵션:

```text
docker run
→ Container 생성 + 실행

-it
→ 현재 터미널과 연결해서 실행

--name python-test
→ Container 이름 지정

python-study
→ 사용할 Image 이름
```

관계:

```text
python-study Image
       ↓ docker run
python-test Container
```

---

# 13. Container 실행 시 app.py 자동 실행

Dockerfile 마지막 줄:

```Dockerfile
CMD ["python", "app.py"]
```

때문에 Container가 시작되면 자동으로:

```bash
python app.py
```

가 실행된다.

출력 예:

```text
Python 분석 환경 실행완료!
pandas version : 2.3.3
matplotlib version : ...
```

---

# 14. 실행 중인 Container 확인

```bash
docker ps
```

## 역할

현재 실행 중인 Container만 확인한다.

이번 실습의 `app.py`는 실행 후 바로 끝나는 프로그램이기 때문에 Container도 바로 종료된다.

따라서:

```bash
docker ps
```

에서 아무것도 나오지 않을 수 있다.

---

# 15. 전체 Container 확인

```bash
docker ps -a
```

## 역할

실행 중인 Container뿐 아니라 종료된 Container까지 모두 확인한다.

예:

```text
CONTAINER ID   IMAGE          STATUS       NAMES
abc123         python-study   Exited (0)   python-test
```

### Exited (0)

```text
Exited
→ Container 종료

0
→ 정상 종료
```

---

# 16. Container 다시 실행

```bash
docker start python-test
```

## 역할

기존에 생성되어 있던 Container를 다시 실행한다.

출력까지 보고 싶다면:

```bash
docker start -a python-test
```

`-a`는 현재 터미널에 Container 출력을 연결한다.

---

# 17. Container 종료

```bash
docker stop python-test
```

## 역할

실행 중인 Container를 정상 종료한다.

이미:

```text
Exited
```

상태라면 이미 종료되어 있는 것이다.

---

# 18. Container 삭제

```bash
docker rm python-test
```

## 역할

Container를 삭제한다.

확인:

```bash
docker ps -a
```

중요:

```text
docker rm
→ Container 삭제

docker rmi
→ Image 삭제
```

둘은 다르다.

---

# 19. Image에 Tag 붙이기

```bash
docker tag python-study python-study:v1
```

## 역할

기존 Image에 새로운 이름표(Tag)를 추가한다.

예:

```text
python-study:latest
python-study:v1
```

두 이름이 같은 Image를 가리킬 수 있다.

Tag는 주로 다음과 같은 상황에서 사용한다.

```text
버전 관리
Docker Hub 업로드
배포 버전 구분
```

예:

```text
python-study:v1
python-study:v2
python-study:1.0
python-study:2.0
```

---

# 20. Image Tag 삭제

```bash
docker rmi python-study:v1
```

특정 Tag를 삭제한다.

확인:

```bash
docker images
```

---

# 21. Image 삭제

```bash
docker rmi python-study
```

또는:

```bash
docker rmi python-study:latest
```

## 역할

로컬 Docker Image를 삭제한다.

단, 해당 Image를 사용하는 Container가 존재하면 Image 삭제가 실패할 수 있다.

그럴 경우:

```bash
docker ps -a
```

로 Container를 찾고:

```bash
docker rm 컨테이너이름
```

으로 Container를 먼저 삭제한다.

그 후:

```bash
docker rmi 이미지이름
```

을 실행한다.

---

# 22. Image와 Container 차이

```text
Image
=
Container를 만들기 위한 설계도

Container
=
Image를 실제로 실행한 인스턴스
```

하나의 Image로 여러 Container를 만들 수 있다.

```text
python-study Image
       │
       ├── python-test1 Container
       ├── python-test2 Container
       └── python-test3 Container
```

---

# 23. 전체 실습 명령 순서

```bash
# 1. 프로젝트 폴더 생성
mkdir python-docker-env
cd python-docker-env


# 2. requirements.txt 생성
echo -e "pandas\nmatplotlib" > requirements.txt


# 3. Docker Hub에서 Python Image 검색
docker search python


# 4. Python Base Image 다운로드
docker pull python:3.10-slim


# 5. 현재 Image 확인
docker images


# 6. Dockerfile 기반 Custom Image 생성
docker build -t python-study .


# 7. 생성된 Image 확인
docker images


# 8. Container 생성 + 실행
docker run -it --name python-test python-study


# 9. 실행 중인 Container 확인
docker ps


# 10. 종료된 Container 포함 전체 확인
docker ps -a


# 11. 기존 Container 다시 실행
docker start python-test


# 출력까지 확인하면서 실행
docker start -a python-test


# 12. Container 종료
docker stop python-test


# 13. Container 삭제
docker rm python-test


# 14. 삭제 확인
docker ps -a


# 15. Image에 Tag 추가
docker tag python-study python-study:v1


# 16. Image 확인
docker images


# 17. v1 Tag 삭제
docker rmi python-study:v1


# 18. Custom Image 삭제
docker rmi python-study


# 19. 최종 Image 확인
docker images
```

---

# 24. Image 관련 명령어

| 명령어 | 역할 |
|---|---|
| `docker search python` | Docker Hub에서 Image 검색 |
| `docker pull python:3.10-slim` | Image 다운로드 |
| `docker images` | 로컬 Image 목록 확인 |
| `docker image ls` | 로컬 Image 목록 확인 |
| `docker build -t python-study .` | Dockerfile로 Image 생성 |
| `docker tag python-study python-study:v1` | Image에 Tag 추가 |
| `docker rmi python-study` | Image 삭제 |

---

# 25. Container 관련 명령어

| 명령어 | 역할 |
|---|---|
| `docker run IMAGE` | Container 생성 + 실행 |
| `docker ps` | 실행 중인 Container 확인 |
| `docker ps -a` | 전체 Container 확인 |
| `docker start NAME` | 기존 Container 다시 실행 |
| `docker stop NAME` | Container 종료 |
| `docker rm NAME` | Container 삭제 |
| `docker logs NAME` | Container 실행 로그 확인 |

---

# 26. Docker 핵심 명령어 의미

```text
search
→ Docker Hub에서 Image 찾기

pull
→ Docker Hub에서 Image 다운로드

build
→ Dockerfile을 이용해 내 Image 만들기

images
→ 로컬 Image 확인

run
→ Image로 Container 생성 + 실행

ps
→ 실행 중인 Container 확인

ps -a
→ 전체 Container 확인

start
→ 기존 Container 다시 실행

stop
→ Container 종료

rm
→ Container 삭제

tag
→ Image에 이름표 / 버전 추가

rmi
→ Image 삭제
```

---

# 27. 자주 발생한 실수

## 1. Build Context 누락

잘못된 명령:

```bash
docker build -t python-study
```

정상:

```bash
docker build -t python-study .
```

---

## 2. Image 이름 띄어쓰기

잘못된 명령:

```bash
docker build -t python -lab
```

Docker가 `-lab`을 새로운 옵션으로 인식한다.

정상:

```bash
docker build -t python-lab .
```

---

## 3. docker images 오타

잘못된 명령:

```bash
docker iamges
```

정상:

```bash
docker images
```

---

# 28. 핵심 개념 최종 정리

## Dockerfile → Image → Container

```text
Dockerfile
   ↓ docker build
Image
   ↓ docker run
Container
```

---

## Docker Hub까지 포함

```text
Docker Hub
   ↓ docker pull
Base Image
   ↓
Dockerfile
   ↓ docker build
Custom Image
   ↓ docker run
Container
```

---

## 이번 실습

```text
Docker Hub

python:3.10-slim
       ↓ docker pull

Base Image
       ↓

Dockerfile
       ↓ docker build

python-study
       ↓ docker run

python-test
       ↓

python app.py 실행
       ↓

프로그램 종료
       ↓

Container Exited (0)
```

---

# 29. 가장 중요하게 기억할 것

```text
Dockerfile
= Image 만드는 설명서

Image
= Container를 만들기 위한 설계도

Container
= Image를 실제로 실행한 것

docker pull
= Image 다운로드

docker build
= Dockerfile로 Image 생성

docker run
= Image로 Container 생성 + 실행

docker rm
= Container 삭제

docker rmi
= Image 삭제
```

핵심 흐름:

```text
pull → build → run
```

단, `docker build`가 필요한 Base Image를 자동으로 받아줄 수 있기 때문에 실제로는:

```text
build → run
```

만 수행하는 경우도 많다.