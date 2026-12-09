# Cosmogenesis Protocol: Publishing Harness v2.1 (`코스모제네시스 프로토콜: 결어긋남의 영토`)

5부작 SF 대서사 소설 집필과 게이미피케이션 계약팩 생성을 2개월(8주) 동안 30개 작업 단위(`WU-01 ~ WU-30`), 7인 멀티에이전트 체제로 운영하기 위한 하네스 워크스페이스입니다.

v2.1에서는 오케스트레이터 핵심 설계 원칙(6장 p.110~119)을 반영하여 **영구 템플릿(`.claude/agents/`)과 런타임 세션 객체(`TeamCreate` → `AgentTool`)의 2단계 분리**, **계층적 데이터 전달(`파일 저장 → SendMessage 경로 알림 → TaskUpdate`)**, **리더 이벤트 루프 경량화 및 피어 투 피어(Peer-to-Peer) 직접 통신**, **역할별 `model` 차등 배정 및 `isolation: "worktree"` 격리**를 표준화했습니다.

## v2.1 핵심 개선 사항 (v2.0 대비)
1. **영구 템플릿 vs 런타임 팀 2단계 스폰 분리**: `.claude/agents/<name>.md`에 7인 에이전트 영구 템플릿을 신설하고, 런타임에는 `TeamCreate`(메타데이터 껍데기) 후 필요한 팀원만 `AgentTool(team_name, name, model, isolation="worktree", prompt)`로 개별·동적 스폰합니다.
2. **계층적 데이터 전달 3단계 표준화**: 대용량 원고·공보·리뷰 데이터를 `SendMessage` 본문에 실어 나르지 않고 `_workspace/handoffs/` 또는 작업 경로에 파일로 먼저 저장한 뒤, **`파일 저장 → SendMessage(경로·요약·상태만 전송) → TaskUpdate(공유 큐 갱신)`** 순서를 강제합니다.
3. **리더 이벤트 루프 경량화 & Peer-to-Peer 직접 채널**: "3인이 넘으면 리더가 무너진다"는 원칙에 따라 `lead-orch`의 메시지 중계 역할을 제거했습니다. `writer-myth` ↔ `writer-sci`, `rev-style`/`rev-canon` ↔ 작성자는 리더를 거치지 않고 `SendMessage`로 직접 통신합니다.
4. **역할별 `model` 차등 배정 및 `isolation: "worktree"`**: 고난도 추론·문학 집필(`lead-orch`, `writer-myth`, `rev-style`)은 최상위 추론 모델(`opus`), 구조화 집필·과학 리서치·스키마 감사·통합(`lore-res`, `writer-sci`, `rev-canon`, `integrator`)은 고속·균형 모델(`sonnet`)로 차등 배정해 비용과 속도를 최적화하고, 동시 작업 충돌을 막기 위해 `isolation: "worktree"`를 기본 적용합니다.
5. **전 에이전트 `## Team Communication Protocol` 표준 섹션**: 모든 `.claude/agents/*.md`와 `.agent/skills/*/SKILL.md`에 수신 대상, 파일 인계 경로, Peer-to-Peer `SendMessage` 대상, `TaskUpdate` 및 에스컬레이션 조건을 명시한 통신 규약 섹션을 내장했습니다.
