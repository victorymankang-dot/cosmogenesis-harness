# Session Handoff Snapshot (`_workspace/handoff_latest.md`)

> 세션 경계 및 Phase 전환 시 `lead-orch`가 갱신하는 영속 인계 포인터입니다.
> 새 세션 시작 시 `CLAUDE.md` 자동 트리거가 이 파일을 가장 먼저 읽습니다.

## 1. 현재 실행 포인터
- **project_version:** `2.1.0` (2-Stage Spawn + Hierarchical File Handoff + Peer-to-Peer)
- **active_phase:** `PHASE-1` (Week 1 — Foundation)
- **active_team_status:** `not_created` (직전 세션 팀 없음)
- **completed_units:** `["WU-01 (rev-canon PASS → merged, reviews/canon/WU-01_audit.md)", "BR-01 (lore/briefs/part1_brief.md, _workspace/handoffs/BR-01_handoff.md)", "WU-02 (lore/master_treatment.md, rev-style PASS / rev-canon PASS, revisions 2)", "WU-03 (lore/style_guide.md, contracts/world_delta.schema.json 1.0.0-rc.1, contracts/CONTRACT_SPEC.md, revisions 1)"]`
- **next_entry_action:**
  1. `_workspace/drift_checklist.md` 5대 항목 사전 검증
  2. ~~WU-01·BR-01·WU-02·WU-03~~ (완료, PHASE-1 작업 단위 전부 merged)
  3. **GATE-1 편집장 결정 대기:** 결정 항목은 `lore/master_treatment.md` §4.6·§4.8, `lore/style_guide.md` §8, `contracts/CONTRACT_SPEC.md` §8(D-1~D-16). 승인 전까지 PHASE-2A `TeamCreate` 보류
  4. GATE-1 승인 후: 결정 사항을 lore-res가 로어 바이블 보정판에 반영(정전 확장 T1~T18 포함), 스키마 `1.0.0-rc.1` → `1.0.0` 동결, PHASE-2A(WU-04~07, BR-02) 착수

## 2. 누적 상태 동기화 체크
- **story_state_version:** `0.3.0` (`last_merged_wu: WU-03`)
- **last_passed_gate:** `none` (다음 게이트: `GATE-1` — 편집장 결정 대기)
- **open_blockers:** `[]`
- **escalated_units:** `[]`

## 3. v2.1 아키텍처 핵심 규약
- **2단계 팀 구성:** `TeamCreate`(껍데기 생성) → `AgentTool(team_name, name, model, isolation="worktree", prompt)` 개별 스폰
- **계층적 데이터 전달:** `① 파일 저장(_workspace/handoffs/) → ② SendMessage(경로+요약만 알림) → ③ TaskUpdate(상태 갱신)`
- **리더 경량화:** `lead-orch`는 이벤트 루프만 담당, 작성자·리뷰어 간 일상 협의는 Peer-to-Peer `SendMessage` 직통 처리
