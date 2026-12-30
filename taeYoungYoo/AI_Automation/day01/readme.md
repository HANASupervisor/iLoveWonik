# 도커 컴포즈 실행
docker compose up -d

http://localhost:5678


docker run -it <이미지 파일명>


api response를 보면 업무에 필요하지않은 다양한 variable들이 존재함.

우선순위	명령어	핵심 목적
1	docker ps -a	전체 컨테이너 상태 확인
2	docker images	이미지 목록 확인
3	docker compose up -d --build	서비스 빌드 및 실행
4	docker compose ps	프로젝트 상태 확인
5	docker compose logs -f	실시간 로그
6	docker logs -f <이름>	개별 컨테이너 로그
7	docker exec -it <이름> sh	컨테이너 내부 진입
8	docker compose exec api sh	Compose 서비스 내부 진입
9	docker stats	리소스 모니터링
10	docker inspect <이름>	컨테이너 상세 정보
11	docker restart <이름>	컨테이너 재시작
12	docker compose down	프로젝트 컨테이너 제거
13	docker network ls	네트워크 목록
14	docker volume ls	데이터 볼륨 목록
15	docker system df	Docker 저장 공간 확인

docker inspect ai_automation-n8n-1 \
  --format '{{json .HostConfig.PortBindings}}'