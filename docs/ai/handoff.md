# 인수인계

- 갱신 시각·작성 도구: 2026-12-11, Claude Code (하네스 REQ-0011)
- 목표: 하네스 `security`의 Bandit 중간 심각도 발견을 예외·억제 없이 코드로 해소
- 작업 폴더·브랜치·기준 커밋: 저장소 루트, `main`, `e4310e6`
- 진행 상태: 완료(미커밋)
- 결정 사항: Bandit 규칙 제외·`# nosec`을 쓰지 않는다. 상세는 하네스 `docs/ai/tasks/REQ-0011/`
- 완료한 변경: `src/ced_taker/store.py`(find_usable을 json_each 바인딩 고정 SQL로, B608), `tests/test_config.py`(가짜 경로 /tmp→/srv, B108), `tests/test_store.py`(find_usable 테스트 2개)
- 미커밋 파일·사용자 기존 변경: 위 변경 파일만 미커밋. 기존 사용자 변경 없음
- 검증 명령·결과: WSL Ubuntu 깨끗한 clone에 diff 적용 후 `PYTHONPATH=src python3 -m unittest discover -s tests -t .` OK. 하네스 `security`: python-sast passed, 전체 통과. Windows에서는 POSIX 전용 모듈(fcntl 등) 때문에 변경 전후 같은 오류가 나 판정에 쓰지 않음
- 미검증 항목·제약: 실제 Hermes 실행 환경에서의 동작은 미확인(테스트만). 실제 에이전트 세션의 규칙·훅 로딩 확인 필요
- 시도했지만 안 된 것: Windows checkout을 WSL에서 직접 테스트하면 CRLF로 셸 스크립트가 깨짐 → 임시 clone으로 검증
- 남은 작업: 커밋 여부 결정, 프로젝트 맥락(`docs/ai/context.md`) 작성
- 다음 시작점: `git status --short`, 현재 브랜치·커밋 및 diff 확인
