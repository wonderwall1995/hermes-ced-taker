# 프로젝트 진입점

프로젝트 규칙과 명령은 `docs/ai/context.md`, 최근 상태는 `docs/ai/handoff.md`, 지속할 결정은 `docs/ai/decisions.md`에서 관리한다. 작업 전에 이 파일들을 읽는다.

공통 규칙은 바깥 private-harness의 `rules/common.md` 한 곳에서 관리하며, 이 프로젝트의 SessionStart 훅이 읽어 세션에 넣는다. Codex는 Git 경계 바깥의 AGENTS.md를 자동으로 읽는다고 가정하지 않는다.

Claude를 하위 폴더에서 직접 시작하면 프로젝트 훅이 로딩되지 않을 수 있다. 프로젝트 Git 루트에서 시작하거나, 하네스의 `run` 명령으로 Git 루트에 진입해 시작한다. 문서가 읽혔다는 이유만으로 훅도 실행됐다고 판단하지 않는다.

훅 실행을 확인할 수 없다면 프로젝트 루트에서 `python .harness/bridge.py --plain`을 실행하고 그 출력 전체를 읽은 뒤 작업한다. 연결 오류이면 이를 해결하거나 사용자에게 알리고 공통 규칙이 적용됐다고 말하지 않는다.

교대 전에 `docs/ai/handoff.md`를 갱신한다. 같은 폴더에서 두 도구가 동시에 파일을 수정하지 않는다.
