# Session & Phase Drift Detection Checklist (`_workspace/drift_checklist.md`)

새 세션 시작 전 및 Phase 전환(`TeamDelete` 직전) 시 `lead-orch`가 아래 5개 항목을 전수 검증한다.

1. **Board ↔ Story State 정합성:** `ops/board.yaml`에서 `status: merged`인 모든 본편 `WU-*`가 `ops/story_state.json`의 `completed_module_summaries`에 동일 순서로 등록되어 있는가?
2. **용어 표류(Terminology Drift) 감사:** `manuscript/`, `contracts/`, `_workspace/` 내 모든 파일에서 `decoherence` 또는 오역(`디코히런스`, `탈결맞음` 등)이 섞이지 않고 **`결어긋남`**으로 통일되어 있는가?
3. **계약 스키마 및 하드SF 테마 검증:** `contracts/drafts/`와 `contracts/release/`의 모든 YAML 파일이 `contracts/world_delta.schema.json` (v1.1.0) 검증을 통과하며, 테라포밍·양자장·워프 드라이브 수치가 `lore/lore_bible.md` 허용 범위 내에 있는가?
4. **수정 루프 상한 및 Worktree 잔존 점검:** `ops/board.yaml`에 `revisions >= 2`이면서 `escalated` 처리되지 않은 항목이나, 병합되지 않은 채 방치된 임시 Git Worktree/브랜치가 없는가?
5. **팀 잔존(Orphan Team) 및 미처리 핸드오프 점검:** 이전 Phase의 `TeamDelete` 누락이나 `_workspace/handoffs/` 내 미통합 서브에이전트 메모(`*_sub_*.md`)가 남아 있지 않은가?
