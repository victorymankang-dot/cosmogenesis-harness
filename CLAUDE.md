# CLAUDE.md — Cosmogenesis Publishing Harness v2.3 (First-Principles Reframing, 4-Layer Transfer & 10-Agent Roster)

이 파일은 Claude Code와 Google Antigravity가 동일한 단일 진실 공급원(Single Source of Truth)을 공유하며, **영구 템플릿(`.claude/agents/`)과 런타임 세션 팀(`TeamCreate` → `AgentTool`)을 분리 운용**하기 위한 루트 포인터입니다.

---

## 1. 새 세션 자동 트리거 포인터 (Session Bootstrap Protocol)
새 세션이 열리면 다른 작업을 시작하기 전에 **반드시 아래 4단계 순서로 자동 초기화**를 수행하세요.

1. **영속 핸드오프 로드:** `_workspace/handoff_latest.md`를 읽어 직전 세션의 `active_phase`, `last_completed_wu`, `open_blockers`, `next_entry_action`을 확인한다.
2. **전역 불변 규칙 및 상태 로드:** `.agent/rules/global_invariants.md`와 `ops/story_state.json`을 읽는다. `ops/board.yaml`(DAG)은 통독하지 않고 필요한 단위만 `tools/harness.py pack`의 Unit 카드로 본다.
3. **Drift 6대 사전 감사 실행:** 먼저 `.venv/bin/python -I tools/harness.py validate`로 1·2·4·5번과 생성물 최신성을 자동 점검하고, 3·6번만 `_workspace/drift_checklist.md`로 확인한다. 6개 항목은(보드-상태 정합성, `결어긋남` 용어 및 `니콜` 인물명 통일, Quantum Woo/유사과학 차단, 스키마 검증, 미해결 `REVISE >= 2`, 잔존 고아 팀/워크트리)을 점검한다.
4. **리더(이벤트 루프) 기동:** `.claude/agents/lead-orch.md`를 로드해 현재 Phase의 실행 모드를 결정한다.
   - `WU-01`, `WU-30` (2인 단순 생성-검증): 팀 미생성, 순차 호출로 경량 실행.
   - 3인 이상 협업 Phase (`PHASE-1`, `PHASE-2A~2E`, `PHASE-3`): **`TeamCreate`**로 팀 메타데이터를 생성한 뒤, 코어 팀원을 **`AgentTool`**로 개별 스폰한다.

---

## 1A. 접기(Fold) 계층 — 토큰 경제·충돌 방지 규약
| 대상 | 단일 원천 | 규칙 |
| :--- | :--- | :--- |
| 작업 컨텍스트 | `ops/fold/index.json` + `ops/fold/profiles.yaml` | 스폰 시 `tools/harness.py pack <WU> <role> --out _workspace/packs/<WU>.<role>.md`를 만들어 경로만 전달한다. 에이전트는 트리트먼트·문체 가이드·바이블을 통독하지 않고, 팩에 없는 절은 인덱스의 줄 범위로만 읽는다 |
| 편집장 결정 | `ops/decisions.yaml` | 새 결정은 다음 `G<게이트>-NNN` ID로 여기에만 기록한다. 문서는 ID를 인용하고 결정을 다시 적지 않는다 |
| 작업 단위 상태 | `ops/status/<ID>.yaml` | 각 브랜치는 자기 단위 파일만 쓴다(`harness.py status`). `board.yaml`의 status는 캐시이며 `main`에서 `lead-orch`만 `harness.py fold`로 갱신한다 |
| 세션 인계 | `_workspace/handoff_latest.md` | 실행 포인터만 둔다. 이력은 `_workspace/log/`에 쓰고 부트스트랩에서 읽지 않는다 |
| 에이전트 명세 | `.claude/agents/*.md` | `.agent/skills/*/SKILL.md`는 `harness.py sync-skills` 생성물이다. 직접 편집하지 않는다 |
| 검증 | `tools/harness.py validate` | 스키마·상태·용어·인물명·제어문자·수정 상한 검사를 에이전트가 손으로 하지 않는다. PR 전 `harness.py check`로 생성물 최신성을 확인한다 |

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
| `lore-res` | `.claude/agents/lore-res.md` | `sonnet` | `worktree` | 집필 1주 선행 리서치팩(`BR-01~06`: 구전 ECC·정보물리·제조 스케일링·하드SF) 독립 팬아웃 공급 |
| `writer-myth` | `.claude/agents/writer-myth.md` | `opus` | `worktree` | 트랙 A(니콜·카엘 중심 역설계·구전 ECC·규제 해킹·현장 빌더 서사 11모듈) 집필 |
| `writer-sci` | `.claude/agents/writer-sci.md` | `sonnet` | `worktree` | 트랙 B(노에시스·42-델타 중심 **테라포밍·양자장(정보물리)·워프 드라이브·제조 스케일링** 9모듈) + 전 모듈 공보·계약 초안 |
| `rev-style` | `.claude/agents/rev-style.md` | `opus` | `worktree` | 문체·서사·빌더 톤·풍자 리듬 총괄 리뷰 (`rev-sagan` 자문 통합) |
| `rev-canon` | `.claude/agents/rev-canon.md` | `sonnet` | `worktree` | 12인 인물·물리·`결어긋남` 용어·계약 스키마 총괄 리뷰 (`rev-hawking`, `rev-feynman`, `rev-sagan` 자문 통합) |
| `integrator` | `.claude/agents/integrator.md` | `sonnet` | `worktree` | 순차 병합(`merge`), 문체 단일화, 부별 계약팩 릴리스, 출판 빌드 |

### 3.2 리뷰어 산하 과학 자문 서브에이전트 3인 (`.claude/agents/`)
코어 팀 통신 부하를 늘리지 않기 위해, 아래 3인은 `rev-canon`과 `rev-style`이 감사 단계(`WU-XX:review`)에서 **병렬 서브에이전트로 위임 호출**합니다. 각 서브에이전트는 `_workspace/handoffs/WU-XX_sub_<name>.md`에 감사 메모를 저장하고, 상위 리뷰어가 이를 단일 `PASS`/`REVISE` 판정으로 통합해 작성자에게 전달합니다.

| 서브에이전트 (`name`) | 영구 템플릿 경로 | 권장 `model` | 상위 리뷰어 | 전담 감사 영역 |
| :--- | :--- | :---: | :---: | :--- |
| `rev-sagan` | `.claude/agents/rev-sagan.md` | `sonnet` *(클라이맥스 `opus` 승격 가능)* | `rev-style` + `rev-canon` | 『코스모스』적 경이와 인문적 시선, 외계생물학·행성 개척·테라포밍 생태 정합성, 인간중심주의 탈피 |
| `rev-hawking` | `.claude/agents/rev-hawking.md` | `sonnet` *(클라이맥스 `opus` 승격 가능)* | `rev-canon` | 일반상대성 이론, 블랙홀·사건의 지평선·중력 시간 지연·시간 차익 제조전, 워프 계량·인과율, 열역학·정보 역설 |
| `rev-feynman` | `.claude/agents/rev-feynman.md` | `sonnet` *(클라이맥스 `opus` 승격 가능)* | `rev-canon` | 양자장(QFT)·정보물리·`결어긋남` 정밀도, 제1원리 공학 실증 원칙, Quantum Woo 및 테크노바블('화물 숭배 과학') 차단 |

---

## 4. 핵심 불변 제약 (v2.3 리프레이밍 포함)
- **제1원리 공학·규제 해킹 우선 원칙:** 물리 법칙 외의 모든 제약(관료 약관, 정치적 금기, 독점 관습)은 협상·우회·해킹 대상이며, 갈등 해결 시 법정 변론보다 제1원리 공학 실증과 제조 스케일링 돌파를 우선한다.
- **Quantum Woo 및 신비주의 금지:** "의식이 현실을 굳힌다"는 모호한 표현을 쓰지 않고, 고밀도 정보 처리·네겐트로피 소산에 의한 국소 양자장 진공 위상 고정으로 서술한다. 고대 신화는 구전 오류 정정 부호(ECC)로 다룬다.
- **인물 및 용어 불변:** `CHAR-01`은 **`니콜(Nicole)`**로 고정하며, `decoherence`는 모든 산출물에서 반드시 **`결어긋남`**으로 표기한다.
- **쓰기 경로·브랜치 격리 및 수정 상한:** 각 에이전트는 `allowed_write_paths` 내부만 수정하고 `main` 직접 푸시를 금지한다(`wu/<id>-<slug>` + `isolation: "worktree"`). 단일 작업 수정은 최대 2회(`max_revisions: 2`)로 제한한다.
