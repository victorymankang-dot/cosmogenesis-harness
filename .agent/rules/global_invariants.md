# Global Invariants: Cosmogenesis Publishing Harness v2.2

## 1. 소유권, Worktree 격리 및 브랜치 보호
- 각 에이전트 및 서브에이전트는 자신의 명세(`allowed_write_paths`) 내부 파일만 수정한다.
- 동시 작업 시 파일 덮어쓰기를 방지하기 위해 병렬 팀원은 `isolation: "worktree"` 환경에서 실행한다.
- `main` 브랜치 직접 푸시는 금지하며, 모든 변경은 `wu/<id>-<slug>` 브랜치와 PR을 거친다.

## 2. 계층적 데이터 전달 및 피어 투 피어 통신 원칙
- 대용량 산출물(원고, 공보 YAML, 리뷰 리포트, 서브에이전트 자문 메모)은 `SendMessage` 본문으로 직접 전달하지 않는다.
- 모든 팀원은 반드시 **`① 파일 저장(_workspace/handoffs/ 또는 지정 경로) → ② SendMessage 경로·요약 알림 → ③ TaskUpdate 상태 갱신`** 3단계 프로토콜을 따른다.
- `lead-orch`는 이벤트 루프(팀 생성·의존성 설정·에스컬레이션·팀 해체)만 담당한다. 작성자(`writer-*`)와 리뷰어(`rev-*`) 간의 일상적 핸드오프와 `REVISE` 수정 협의는 리더를 거치지 않고 `SendMessage` 피어 투 피어 채널로 직접 수행한다.

## 3. 리뷰어 서브에이전트 위임 및 단일 판정 원칙
- `rev-sagan`, `rev-hawking`, `rev-feynman`은 `rev-canon` 및 `rev-style` 산하에서 병렬 서브에이전트로 호출된다.
- 서브에이전트는 작성자에게 직접 `REVISE`를 쏟아내지 않는다. 각 서브에이전트가 `_workspace/handoffs/WU-XX_sub_<name>.md`에 감사 메모를 남기면, 상위 리뷰어(`rev-canon`, `rev-style`)가 충돌하는 지적을 조정해 단일 `reviews/canon/` 또는 `reviews/style/` 리포트로 통합 발송한다.

## 4. 2단계 팀 구성, 수정 상한 및 용어 불변
- 2인 단순 생성-검증 단위(`WU-01`, `WU-30`)는 팀을 생성하지 않고 순차 호출로 실행한다.
- 단일 작업 단위(`WU-*`)의 반려-수정 사이클은 **최대 2회(`max_revisions: 2`)**로 제한하며, 초과 시 `lead-orch`가 편집장에게 에스컬레이션한다.
- 기술 용어 `decoherence`는 모든 원고·계약·리포트에서 예외 없이 **`결어긋남`**으로 통일한다.
- 하드SF 테마(테라포밍, 양자장, 워프 드라이브)는 실제 물리 원리와 작중 SF 도약 경계를 명시적으로 지켜야 하며, 유사과학적 비약을 허용하지 않는다.
