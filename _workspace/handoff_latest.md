# Session Handoff Snapshot (`_workspace/handoff_latest.md`)

> 세션 경계 및 Phase 전환 시 `lead-orch`가 갱신하는 영속 인계 포인터입니다.
> 새 세션 시작 시 `CLAUDE.md` 자동 트리거가 이 파일을 가장 먼저 읽습니다.

## 1. 현재 실행 포인터
- **project_version:** `2.1.0` (2-Stage Spawn + Hierarchical File Handoff + Peer-to-Peer)
- **active_phase:** `PHASE-1` (Week 1 — Foundation)
- **active_team_status:** `not_created` (직전 세션 팀 없음)
- **completed_units:** `["WU-01 (rev-canon PASS → merged, reviews/canon/WU-01_audit.md)", "BR-01 (lore/briefs/part1_brief.md, _workspace/handoffs/BR-01_handoff.md)"]`
- **next_entry_action:**
  1. `_workspace/drift_checklist.md` 5대 항목 사전 검증
  2. ~~WU-01 최종 승인~~ (완료). ~~BR-01~~ (완료). WU-01 비차단 노트 9건과 BR-01 미결 질문 Q1~Q12(part1_brief.md §8)는 WU-02·WU-03에서 결정
  3. `WU-01` 승인 후 `TeamCreate(team_name="phase1-foundation")` 실행 → `.claude/agents/` 템플릿 기반으로 필요한 팀원만 `AgentTool(isolation="worktree")`로 개별 스폰해 `WU-02`, `WU-03` 병렬 팬아웃

## 2. 누적 상태 동기화 체크
- **story_state_version:** `0.2.1` (`last_merged_wu: WU-01`)
- **last_passed_gate:** `none` (다음 게이트: `GATE-1`)
- **open_blockers:** `[]`
- **escalated_units:** `[]`

## 3. v2.1 아키텍처 핵심 규약
- **2단계 팀 구성:** `TeamCreate`(껍데기 생성) → `AgentTool(team_name, name, model, isolation="worktree", prompt)` 개별 스폰
- **계층적 데이터 전달:** `① 파일 저장(_workspace/handoffs/) → ② SendMessage(경로+요약만 알림) → ③ TaskUpdate(상태 갱신)`
- **리더 경량화:** `lead-orch`는 이벤트 루프만 담당, 작성자·리뷰어 간 일상 협의는 Peer-to-Peer `SendMessage` 직통 처리
