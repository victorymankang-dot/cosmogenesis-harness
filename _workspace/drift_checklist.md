# Session & Phase Drift Detection Checklist (`_workspace/drift_checklist.md`)

새 세션 시작 전 및 Phase 전환(`TeamDelete` 직전) 시 `lead-orch`가 아래 6개 항목을 전수 검증한다.

> **자동화:** 1·2·4·5번은 `.venv/bin/python -I tools/harness.py validate`가 검사한다. 사람이 읽어 판단할 항목은 3(양자 신비주의)·6(미통합 메모)뿐이다.

1. **Board ↔ Story State 정합성:** `ops/board.yaml`에서 `status: merged`인 모든 본편 `WU-*`가 `ops/story_state.json`의 `completed_module_summaries`에 동일 순서로 등록되어 있는가?
2. **용어 및 인물명 표류(Terminology & Canon Name Drift) 감사:** `manuscript/`, `contracts/`, `_workspace/` 내 모든 파일에서 `decoherence` 오역(`디코히런스`, `탈결맞음`) 없이 **`결어긋남`**으로, `CHAR-01` 주인공명이 **`니콜(Nicole)`**로 100% 통일되어 있는가?
3. **정보물리·제1원리 감사 (Quantum Woo 차단):** 원고나 설정 파일에 "인간의 의식/마음이 양자를 바꾼다"는 양자 신비주의 표현이나 근거 없는 테크노바블이 섞여 있지 않은가?
4. **계약 스키마 및 하드SF 테마 검증:** `contracts/drafts/`와 `contracts/release/`의 모든 YAML 파일이 `contracts/world_delta.schema.json` (v1.1.0) 검증을 통과하며, 테라포밍·양자장·워프 드라이브 수치가 `lore/lore_bible.md` (v1.2) 허용 범위 내에 있는가?
5. **수정 루프 상한 및 Worktree 잔존 점검:** `ops/board.yaml`에 `revisions >= 2`이면서 `escalated` 처리되지 않은 항목이나, 병합되지 않은 채 방치된 임시 Git Worktree/브랜치가 없는가?
6. **팀 잔존(Orphan Team) 및 미처리 핸드오프 점검:** 이전 Phase의 `TeamDelete` 누락이나 `_workspace/handoffs/` 내 미통합 서브에이전트 메모(`*_sub_*.md`)가 남아 있지 않은가?
