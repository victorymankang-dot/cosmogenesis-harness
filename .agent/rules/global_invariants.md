# Global Invariants: Cosmogenesis Publishing Harness v2.1

## 1. 소유권, Worktree 격리 및 브랜치 보호
- 각 에이전트는 자신의 명세(`allowed_write_paths`) 내부 파일만 수정한다.
- 동시 작업 시 파일 덮어쓰기를 방지하기 위해 병렬 팀원은 `isolation: "worktree"` 환경에서 실행한다.
- `main` 브랜치 직접 푸시는 금지하며, 모든 변경은 `wu/<id>-<slug>` 브랜치와 PR을 거친다.

## 2. 계층적 데이터 전달 및 피어 투 피어 통신 원칙
- 대용량 산출물(원고, 공보 YAML, 리뷰 리포트)은 `SendMessage` 본문으로 직접 전달하지 않는다.
- 모든 팀원은 반드시 **`① 파일 저장(_workspace/handoffs/ 또는 지정 경로) → ② SendMessage 경로·요약 알림 → ③ TaskUpdate 상태 갱신`** 3단계 프로토콜을 따른다.
- `lead-orch`는 이벤트 루프(팀 생성·의존성 설정·에스컬레이션·팀 해체)만 담당한다. 작성자(`writer-*`)와 리뷰어(`rev-*`) 간의 일상적 핸드오프와 `REVISE` 수정 협의는 리더를 거치지 않고 `SendMessage` 피어 투 피어 채널로 직접 수행한다.

## 3. 2단계 팀 구성 및 하이브리드 실행 정책
- 2인 단순 생성-검증 단위(`WU-01`, `WU-30`)는 팀을 생성하지 않고 순차 호출로 실행한다.
- 3인 이상 협업 Phase는 `TeamCreate`로 팀 메타데이터를 생성한 뒤 필요한 팀원만 `AgentTool(team_name, name, model, isolation="worktree", prompt)`로 개별 스폰하며, 실행 중 추가 인력이 필요할 때만 동적으로 스폰한다.
- 단일 작업 단위(`WU-*`)의 반려-수정 사이클은 **최대 2회(`max_revisions: 2`)**로 제한하며, 초과 시 `lead-orch`가 편집장에게 에스컬레이션한다.

## 4. 용어 불변 및 컨텍스트 슬라이싱
- 기술 용어 `decoherence`는 모든 원고·계약·리포트에서 예외 없이 **`결어긋남`**으로 통일한다.
- 본편 집필 시 `[1) 모듈 비트시트 + 2) 직전 모듈 500자 요약 + 3) ops/story_state.json + 4) 해당 부 리서치팩]` 4종 슬라이스만 런타임 `prompt`에 주입한다.
