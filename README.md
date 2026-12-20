# g40-p01-sandbox

P01 시범 저장소. 맥미니 게이트웨이의 작업자(Claude Code)가 뮤즈의 요청을 받아 고치는 연습장이다.
내용은 P04 버스 도착 표시기의 데이터 처리 부분이다.

- 바깥 의존성 없음 (Python 표준 라이브러리만). 테스트: `python3 -m pytest -q`
- `tests/fixtures/`의 데이터는 LTA DataMall BusArrival 응답 형식을 흉내 낸 **가짜 데이터**다. 실제 API 키·실제 응답을 넣지 않는다
- main에는 PR로만 반영한다 (직접 push·강제 push 금지 규칙)
