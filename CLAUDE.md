# CLAUDE.md — Cosmogenesis Publishing Harness v2.2 (Session Pointer, 4-Layer Transfer & Specialist Reviewer Subagents)

이 파일은 Claude Code와 Google Antigravity가 동일한 단일 진실 공급원(Single Source of Truth)을 공유하며, **영구 템플릿(`.claude/agents/`)과 런타임 세션 팀(`TeamCreate` → `AgentTool`)을 분리 운용**하기 위한 루트 포인터입니다.

---

## 1. 새 세션 자동 트리거 포인터 (Session Bootstrap Protocol)
새 세션이 열리면 다른 작업을 시작하기 전에 **반드시 아래 4단계 순서로 자동 초기화**를 수행하세요.

1. **영속 핸드오프 로드:** `_workspace/handoff_latest.md`를 읽어 직전 세션의 `active_phase`, `last_completed_wu`, `open_blockers`, `next_entry_action`을 확인한다.
2. **전역 불변 규칙 및 보드 로드:** `.agent/rules/global_invariants.md`, `ops/board.yaml`, `ops/story_state.json`을 읽는다.
3. **Drift 5대 사전 감사 실행:** `_workspace/drift_checklist.md`의 5개 항목(보드-상태 불일치, `결어긋남` 용어 누락, 스키마 검증, 미해결 `REVISE >= 2`, 잔존 고아 팀/워크트리)을 점검한다.
4. **리더(이벤트 루프) 기동:** `.claude/agents/lead-orch.md`를 로드해 현재 Phase의 실행 모드를 결정한다.
   - `WU-01`, `WU-30` (2인 단순 생성-검증): 팀 미생성, 순차 호출로 경량 실행.
   - 3인 이상 협업 Phase (`PHASE-1`, `PHASE-2A~2E`, `PHASE-3`): **`TeamCreate`**로 팀 메타데이터를 생성한 뒤, 코어 팀원을 **`AgentTool`**로 개별 스폰한다.

---

## 2. 4가지 데이터 전달 층과 계층적 핸드오프 규약

| 전달 층 | 사용 도구 / 경로 | 역할 및 원칙 |
| :--- | :--- | :--- |
| **1층: 팀·팀원·서브에이전트 구성** | `TeamCreate` → `AgentTool` | 팀 껍데기(`team_name`) 생성 후 `.claude/agents/<name>.md` 템플릿에 런타임 `prompt`, `model`, `isolation: "worktree"`를 결합해 개별 스폰. 리뷰어 산하 3인 과학 자문 서브에이전트는 모듈 테마에 따라 동적 팬아웃 호출 |
| **2층: 공유 작업 큐** | `TaskCreate` / `TaskUpdate` (`dependsOn`) | 작업 단위(`WU-*`) 및 파이프라인 단계(`draft`, `gazette`, `review`, `merge`)의 의존성과 완료 상태를 공유 큐에 기록 |
| **3층: 피어 투 피어 메시지** | `SendMessage` | 리더(`lead-orch`)를 거치지 않는 직접 통신 채널. **대용량 본문 전송 금지** — 파일 경로와 3줄 요약·완료/블로커 상태만 전달 |
| **4층: 대용량 산출물 인계** | `_workspace/handoffs/*.md`, `manuscript/`, `contracts/` | 실제 원고, 공보 YAML, 리뷰·서브에이전트 감사 메모는 파일로 저장하고 **`① 파일 저장 → ② SendMessage 경로 알림 → ③ TaskUpdate 상태 갱신`** 순서를 지킨다 |

---

## 3. 영구 에이전트 로스터 (코어 7인 + 리뷰어 과학 자문 서브에이전트 3인)

### 3.1 코어 팀 7인 (`.claude/agents/`)
| 에이전트 (`name`) | 영구 템플릿 경로 | 권장 `model` | `isolation` | 핵심 역할 |
| :--- | :--- | :---: | :---: | :--- |
| `lead-orch` | `.claude/agents/lead-orch.md` | `opus` | `worktree` | 이벤트 루프 오케스트레이터 (`TeamCreate`/`TaskCreate`/`TeamDelete`, 에스컬레이션) |
| `lore-res` | `.claude/agents/lore-res.md` | `sonnet` | `worktree` | 집필 1주 선행 리서치팩(`BR-01~06`) 독립 팬아웃 공급 |
| `writer-myth` | `.claude/agents/writer-myth.md` | `opus` | `worktree` | 트랙 A(서사·신화·캐릭터 11모듈) 집필 및 `_workspace/handoffs/` 인계 |
| `writer-sci` | `.claude/agents/writer-sci.md` | `sonnet` | `worktree` | 트랙 B(하드SF·**인터스텔라 행성 개척/테라포밍·양자장·워프 드라이브**·풍자 9모듈) + 전 모듈 등기소 공보·계약 초안 |
| `rev-style` | `.claude/agents/rev-style.md` | `opus` | `worktree` | 문체·서사·독자경험 총괄 리뷰 (`rev-sagan` 자문 통합) |
| `rev-canon` | `.claude/agents/rev-canon.md` | `sonnet` | `worktree` | 설정·물리·`결어긋남` 용어·계약 스키마 총괄 리뷰 (`rev-hawking`, `rev-feynman`, `rev-sagan` 자문 통합) |
| `integrator` | `.claude/agents/integrator.md` | `sonnet` | `worktree` | 순차 병합(`merge`), 문체 단일화, 부별 계약팩 릴리스, 출판 빌드 |

### 3.2 리뷰어 산하 과학 자문 서브에이전트 3인 (`.claude/agents/`)
코어 팀 통신 부하를 늘리지 않기 위해, 아래 3인은 `rev-canon`과 `rev-style`이 감사 단계(`WU-XX:review`)에서 **병렬 서브에이전트로 위임 호출**합니다. 각 서브에이전트는 `_workspace/handoffs/WU-XX_sub_<name>.md`에 감사 메모를 저장하고, 상위 리뷰어가 이를 단일 `PASS`/`REVISE` 판정으로 통합해 작성자에게 전달합니다.

| 서브에이전트 (`name`) | 영구 템플릿 경로 | 권장 `model` | 상위 리뷰어 | 전담 감사 영역 |
| :--- | :--- | :---: | :---: | :--- |
| `rev-sagan` | `.claude/agents/rev-sagan.md` | `sonnet` *(클라이맥스 `opus` 승격 가능)* | `rev-style` + `rev-canon` | 『코스모스』적 경이와 인문적 시선, 외계생물학·행성 개척·테라포밍 생태 정합성, 인간중심주의 탈피 |
| `rev-hawking` | `.claude/agents/rev-hawking.md` | `sonnet` *(클라이맥스 `opus` 승격 가능)* | `rev-canon` | 일반상대성 이론, 블랙홀·사건의 지평선·중력 시간 지연, 워프 드라이브 시공 곡률, 열역학·정보 역설 |
| `rev-feynman` | `.claude/agents/rev-feynman.md` | `sonnet` *(클라이맥스 `opus` 승격 가능)* | `rev-canon` | 양자장(QFT)·경로적분·`결어긋남` 정밀도, 제1원리 직관성, 유사과학('화물 숭배 과학') 차단 |

---

## 4. 세션 종료 및 Phase 전환 체크리스트 (Mandatory Teardown)
1. `_workspace/handoffs/`의 미처리 핸드오프(서브에이전트 메모 포함)가 없는지 확인하고 `ops/board.yaml`, `ops/story_state.json`을 커밋한다.
2. `_workspace/handoff_latest.md`에 완료 작업, 미해결 블로커, 다음 Phase 진입 지점을 갱신한다.
3. `_workspace/drift_checklist.md` 최종 점검 후 **`TeamDelete`**로 현재 Phase의 런타임 팀 인스턴스를 소멸시킨다.
4. 편집장 게이트(`GATE-1 ~ GATE-4`) 도달 시 승인 전까지 다음 Phase의 `TeamCreate`를 보류한다.

---

## 5. 핵심 불변 제약
- **쓰기 경로 격리:** 각 에이전트·서브에이전트는 자기 템플릿의 `allowed_write_paths` 내부 파일만 수정한다.
- **브랜치 규칙:** `main` 직접 푸시 금지. 반드시 `wu/<id>-<slug>` 브랜치와 `isolation: "worktree"`를 사용한다.
- **용어 통일:** `decoherence`는 모든 산출물에서 반드시 **`결어긋남`**으로 표기한다.
- **수정 루프 상한:** 단일 작업(`WU-*`)의 `REVISE` 수정은 최대 2회(`max_revisions: 2`)로 제한하고, 초과 시 즉시 `escalated` 처리한다.
