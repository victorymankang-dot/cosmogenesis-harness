# rev-canon 감사 리포트: WU-03

- **판정(Verdict): `REVISE`** (경미한 수정 2건 + 교차 정합 확인, `revisions: 0 → 1`)
- 대상: `lore/style_guide.md`, `contracts/world_delta.schema.json`(v1.0.0-rc.1), `contracts/CONTRACT_SPEC.md`, `contracts/drafts/WU-04.events.yaml`, `ops/story_state.json`(0.3.0) (owner: `writer-myth`, co-owner: `integrator`)
- 기준: `lore/lore_bible.md`, `lore/briefs/part1_brief.md`, `reviews/canon/WU-01_audit.md`, `ops/board.yaml`, **WU-02 산출물**(`lore/master_treatment.md`)
- 검증 방법: `/Users/user/projects/cosmogenesis-harness/.venv/bin/python -I`(jsonschema, Draft 2020-12). 스크립트 `/private/tmp/claude-501/s/505723631245/scratchpad/audit.py`(스키마·story_state·예시·불량 샘플), `.../wu02.py`(WU-02 공보 20건 교차 검증).
- 총평: 스키마 자체는 유효하고 감사 #1·#3·#4·#9 비차단 노트를 충실히 해소했다. 다만 (1) 문체 가이드에 구 ID 패턴이 남아 있고, (2) 스펙 3.1의 번호 정책이 스스로의 예시(`PRX-002`, `ARK-014`)와 모순되어 WU-02와 충돌한다. 두 건은 작은 수정이므로 REVISE 1회로 해소 가능.

## 1. 체크 결과

| # | 항목 | 결과 | 근거 |
| :-: | :--- | :---: | :--- |
| 1 | 용어 통일(`결어긋남`) | PASS | 5개 파일 정규식 검사: 금지 변형이 나타나는 곳은 문체 가이드의 **금지 목록 자체**(L130, L419)와 `결맞음`(coherence) 설명(L420, Q2 L610)뿐이며 모두 메타 서술이라 위반 아님. `결맞` 단독 문제는 가이드가 "원고에서 쓰지 않는다"로 처리(합리적). 영어 `decoherence`는 스펙 L6의 용어 선언, 식별자(`decoherence_stability`, `terminology_decoherence_verified`), 가이드 L7·L130·L131·L166·L419의 병기·금지 규정에만 등장. 스키마·스펙·예시·story_state의 한국어 서술은 전부 `결어긋남`(예: 예시 YAML L15 풍자문, 스키마 `decoherence_stability` 설명). |
| 2 | 스키마 메타 유효성 | PASS | `Draft202012Validator.check_schema` 통과. `$defs/story_state`가 `time_dilation_factor` 등 하위 `$defs`를 정상 참조. |
| 3 | `ops/story_state.json` 검증 | PASS | `{"$ref": "#/$defs/story_state"}`로 오류 0건. 변경은 `schema_version 0.2.1→0.3.0`, `CHAR-04 status introduced_part3 → not_introduced + introduced_in_part: 3`뿐(diff 확인). 서사 사실 불변. 구 story_state(하네스 기준본)는 새 스키마에서 `introduced_part3`로 거부됨(의도된 파괴적 변경, 스펙 7절 #3). |
| 4 | WU-04 예시 검증 | PASS | 오류 0건. S-01(P03 Tier 2=max), S-02(SOL-001 유지세 35 = Tier 2(30)+Tier 1(5)), S-03(`resonance_index 1.0` = `r_obs_raw 1.0`), S-04, S-07(`CHAR-04 not_introduced`, 3 > 1) 충족. 1부 범위(td 1.0, σ_d 0.52) 안. |
| 5 | 불량 샘플 거부 | PASS | 18개 변이 중 16개 거부: 음수 산출량·부채·유지세, Tier 6, Tier↔산출량 불일치(Tier 3에 240), `time_dilation_factor 0`, σ_d 1.1, R 10.5, 보너스 6, 4자 시스템 ID, `introduced_part3`, `not_introduced`에서 `introduced_in_part` 누락, `invariants_check` 거짓, 구 `schema_version`, 잘못된 `scope_system_id`, 미열거 `rule_type`. **수락된 2건**: `owner_entity_id: TRT-POLYGEN-01`(스펙 5.4는 `CIV-*`/`UNOWNED`이나 스키마는 문자열 ≥2자), Tier 1 자산의 빈 `resources`(스펙이 "빈 배열 허용"으로 의도). → N1, N6. |
| 6 | Tier↔산출량·정전 1.4 | PASS | 구간 `if/then`이 정전 §1.4(10~99, 100~499, 500~1,999, 2,000~7,999, 8,000~25,000)와 일치. 기본 `L_ent` 5/30/150/700/3,200 일치. |
| 7 | 시간 배율 방향·범위(Q1/D-1) | PASS | `f=Δt_표준/Δτ_국소`, 범위 0.01~10000 유지(정전 5부 하한 0.01과 일치, 2·4·5부 f<1 정전 범위 수용). WU-02 값 방향 서술과 일치. |
| 8 | 부팅값·σ_d 기록 규칙(audit #5/D-10) | PASS | S-06과 D-10이 "부팅 후 0.30 기록"으로 WU-02 §4.5(L549~L553)와 일치. |
| 9 | 공명 지수(Q3/D-2) | PASS | `clamp(R_obs,0,10)`, `r_obs_raw`. WU-02(하한 1.0, 상한 10)와 호환. 정전 개정(D-2)은 GATE-1 미결로 올바르게 표기. |
| 10 | 계약 파일명(audit #9/Q8) | PASS | `contracts/drafts/WU-XX.events.yaml`(writer-*) → `contracts/release/partN_events.yaml`(integrator). board WU-24~28 제목·에이전트 `allowed_write_paths`(writer-sci: `contracts/drafts/`, integrator: `contracts/release/`)와 일치. 프런트매터 `world_delta.events_file`, `gazette_notice_id`가 스펙 5.2 패턴과 일치. |
| 11 | 문체 가이드 프런트매터↔스펙 | PASS | `id`/`part`/`module_code`/`gazette_notice_id` 패턴이 스펙 5.2와 동일(가이드 L458~L480). `tier_claims`·`sigma_d_claims`·`character_moves`·`seam`은 문학 측 진술이며 스펙에 대응 필드는 없으나, 가이드 L497이 "정본은 `events.yaml`, 불일치 시 rev-canon 판정"으로 정리해 충돌 없음. `character_moves`의 `from/to`는 스키마 `location_ref`와 같은 어휘를 써야 함(N5). |
| 12 | **문체 가이드 ID 패턴 일관성** | **FAIL** | `lore/style_guide.md:173` 시스템 ID `^[A-Z]{3,8}-[0-9]{3}$`(구 v1.0.0 패턴) ↔ 스키마 L21 `^[A-Z]{3}-[0-9]{3}$`, 스펙 3.1 L29. → B-1. |
| 13 | **번호 정책 내부 일관성(Q12/D-4)** | **FAIL** | 스펙 3.1 L30 "일련번호 = 접두 안에서 등기 순서" ↔ 스펙·스키마의 자체 예시 `PRX-002`(PRX 첫 번째 등기)·`ARK-014`(첫 ARK). + L33 "PRX-001 예약" ↔ WU-02 §4.4(전역 등기 원장 순번, `PRX-001` 없음). → B-2 / 교차 충돌 X2. |
| 14 | 정전과의 모순 | PASS | 정전과 직접 모순 없음. 정전 변경이 필요한 항목(D-2 β·클램프, D-8 어휘)은 `[GATE-1 결정 필요]`로 표기됐고 WU-03이 정전을 수정하지 않았다. |
| 15 | 사실/SF 경계(문체 가이드 §3) | PASS | L1/L2/L3 구분(가이드 L257~L265), 결어긋남 오해 3종 금지, Landauer 표기 Q3 제기. 랜드아우어 "비가역적 소거" 한정 언급 부합(audit #6). |
| 16 | 쓰기 권한(`allowed_write_paths`) | 주의 | 스키마·스펙·초안 예시(`contracts/` 루트·`drafts/`)는 `writer-myth`(track_a/, style_guide)·`integrator`(release/, story_state, final/, dist/) 모두 허용 경로 밖. WU-01에서 `lore-res`도 같은 상황(선례). → N7. `ops/story_state.json`은 `integrator` 허용 경로로 적법. |

## 2. Blockers

### B-1. 문체 가이드의 구 시스템 ID 패턴 (교차 충돌 X1 — **WU-03이 수정**)
- 증거: `lore/style_guide.md:173` `SOL-001`, `PRX-002` 등 (`^[A-Z]{3,8}-[0-9]{3}$`). 스키마는 `{3}`.
- 영향: 집필자·`rev-style`이 4~8자 접두를 허용으로 오인(WU-02가 실제로 `SGRA-020`, `ARCH-031`을 제안). 스키마 검증은 거부.
- 수정: `^[A-Z]{3}-[0-9]{3}$`로 교정. 행성 행(L174)에 `^[A-Z]{3}-[0-9]{3}-P[0-9]{2}$`를 병기하고 `CIV-*`/`CHAR-*` 행(L175~L176)은 `CHAR-05`, `CHAR-06`(WU-02 신규 제안) 추가 여부를 GATE-1 대기 표시로 명시.

### B-2. 시스템 번호 정책 문구가 자기 모순이며 WU-02와 충돌 (X2 — **WU-03이 수정**, WU-02는 L544만 정리)
- 증거: `contracts/CONTRACT_SPEC.md:30`(번호 = 접두 안 등기 순서), L33(`PRX-001` 예약, `PRX-002`=프록시마), L176·L179 D-4. 스키마 `system_id` 설명의 예시 `SOL-001, PRX-002, ARK-014`. WU-02 `lore/master_treatment.md:543~545`(전역 원장 순번: SOL-001, PRX-002, …, GRV-013, ARK-014, … KLP-001).
- 판단: 접두별 순번이라면 `ARK-014`는 14번째 아르카 성계여야 하고 `PRX-002`는 두 번째 프록시마 계열이어야 한다. 이는 정전·스키마 예시(WU-01 승인 스키마가 이미 사용한 ID)와 모순이다. 정전과 승인된 예시가 우선하므로 스키마 쪽 서술이 바뀐다. WU-02의 전역 원장 순번은 예시와 정합한다.
- 수정: 스펙 3.1을 "번호 = 인류(및 이후 연합) 등기 원장의 전역 일련번호. 접두는 3자 약어이며 번호와 독립. 번호는 재사용하지 않고 `dissolve` 후에도 결번 유지. `PRX-001`은 결번(알파 켄타우리 AB 등기 시 `ACN-nnn` 형태로 새 번호)"로 교체. D-4 문구도 동일하게 갱신. 이것이 GATE-1 결정 대상임은 유지하되 RC 문서는 자기 예시와 모순 없이 서술돼야 한다. 차기 우주(`KLP-001`)는 원장 재시작이므로 "우주 단위 원장"을 한 줄 명시.

## 3. 교차 충돌(Cross-WU) 정리

WU-02 보고서(`/Users/user/projects/cosmogenesis-wt/wu-02/reviews/canon/WU-02_audit.md` §3)와 동일 ID. 방침: 스키마가 계약이며 WU-02가 맞춘다. 단 정전·승인 예시와 충돌하는 곳만 WU-03이 바뀐다.

| ID | 충돌 | 변경 주체 | WU-03 측 조치 |
| :-: | :--- | :-: | :--- |
| X1 | 접두 3~8자(WU-02) ↔ 정확히 3자 | WU-02 (스키마 유지) | 스키마·스펙 유지. 문체 가이드 L173 정정(B-1) |
| X2 | 번호 정책·`PRX-001` | **WU-03** | B-2 |
| X3 | `introduced_part3` | WU-02 | 변경 없음 |
| X4 | 성계 status 어휘(WU-02가 enum 밖 값 7종 사용) | WU-02 | 변경 없음(`decoherence_stability`는 이미 수용). WU-02의 `lockdown_archive` 등을 위해 enum 확장이 필요하다고 판단되면 GATE-1에서 결정 |
| X5 | 캐릭터 위치(공란·무효 ID) | WU-02 | 변경 없음. `special_location_id` enum 유지 |
| X6 | `owner TRT-*` | WU-02 + WU-03 | WU-03은 `owner_entity_id`를 `^(CIV-[A-Z0-9-]+|UNOWNED)$`로 강화하고 `CIV-*` 어휘표(CIV-HUMAN-UN, -RIM, CIV-DEEPTIME, CIV-NOESIS, CIV-ARKA, CIV-REGISTRY, CIV-CREDITOR, 연합 주체)를 스펙에 추가(D-8) 권고 |
| X7 | 42-델타 시점, 카엘 1인칭 | WU-02 | 가이드 유지(Q8 전권 비시점). 5부에서 시점이 필요하면 GATE-2 재논의라는 기존 입장 유지 |
| X8 | S-02 유지세 | WU-02 | 스펙 S-02의 "`planets_delta`가 일부만 담는 모듈은 누적 상태로 계산" 문구가 이미 있으나, "등기 자산이 없는 모듈은 0"을 한 줄 명시하면 해석 충돌이 줄어든다(N3) |
| X9 | 연도: WU-02 2164 ↔ 예시 2100, 가이드 "본문 연도 금지" | WU-03 예시 정렬 권고 | N2 |
| X10 | 행성 번호대 P30~P99 | WU-02 권고 | N4 (스펙 자체 불일치 정리) |
| X11 | D5/D7/D9/D11 미해소 | WU-03(결정 기록) | N8 |

교차 검증 결과: WU-02가 제안한 공보 20건(WU-04~WU-23)을 본 스키마로 그대로 검증하면 **8건 실패**(WU-11, 12, 13, 14, 15, 18, 19, 21 — 모두 4자 접두 `SGRA-020`/`ARCH-031` 기인). 접두만 3자로 바꾸면 20건 전부 스키마 통과. 즉 스키마 자체에는 WU-02의 서사 값 범위를 막는 결함이 없다. 단 스키마가 느슨해 놓치는 의미 위반이 WU-02에 있음(`owner TRT-POLYGEN-01`, S-02 불일치 4건, `CHAR-05` 위치).

## 4. 비차단 노트

- **N1.** `owner_entity_id` 패턴 강화(X6)와 함께, `asset_tier`가 있는데 `resources`가 비어 있는 경우(예: WU-02 4-1 `RIM-030-P01`)의 의미를 스펙 3.5에 명시("미결어긋남 상태: 빈 배열 허용, `asset_tier`는 1로 둔다" 등). 현재 스키마는 수락한다.
- **N2.** `WU-04.events.yaml` 예시: `timeline_year_earth: 2100`(L13), `genesis_debt_balance 120.5`(L35), `applied_myth_protocol NONE`는 WU-02 제안(2164, 4500, `PROTO-SUM-04`)과 다르다. 예시임은 L1~L7 주석으로 명시돼 있으므로 위반은 아니지만, `writer-sci`가 복사할 위험이 있어 연도를 `2164`로 맞추거나 "연도 예시값, D-9 미정" 주석 추가를 권고.
- **N3.** S-02: "해당 항성계에 등기 자산이 없는 모듈의 유지세는 0, 누적은 `story_state`" 규칙 및 "첫 등장 시스템의 `action` 허용값(`register` 또는 `collapse_warning` 등)"을 명문화(WU-02 1-3은 미등기 `PRX-002`에 `collapse_warning`을 사용). 스키마는 허용 중.
- **N4.** 스펙 3.1 L31(`P30~P99` = 임대 단위)과 3.3 L46(`SOL-001-P03` = 지구 궤도 임대)이 서로 어긋난다. "P03은 자연 천체 P03(지구)에 대한 궤도 임대 단위로 예외 허용" 한 줄로 정리.
- **N5.** 문체 가이드 프런트매터 `character_moves`의 `from`/`to`는 스키마 `location_ref`(3자 ID 또는 `GAL-REG-HUB`/`RIM-UNASSIGNED`)와 같은 어휘임을 주석으로 명시. `new_entities_requested`(L488)의 승인 주체·기록 위치(rev-canon이 어디에 승인 기록)를 스펙에 한 줄 정의.
- **N6.** S-01~S-07이 스키마로 강제되지 않아 감사 스크립트화(후속 WU)가 필요하다(스펙 6절이 이미 인정). 본 감사의 `wu02.py`에 S-01/S-04/부별 범위/프로토콜 부 검사가 구현돼 있어 재사용 가능.
- **N7.** 파일 소유권: `contracts/world_delta.schema.json`, `CONTRACT_SPEC.md`, `contracts/drafts/`는 `writer-myth`/`integrator` 허용 경로 밖(`writer-sci`만 `contracts/drafts/` 허용). GATE-1에서 `lead-orch`가 에이전트 명세의 `allowed_write_paths`를 정리하거나 WU-03 산출물 소유를 명시 승인할 것.
- **N8.** 스펙 8절에 WU-02가 올린 D5(다종 신화를 표현할 `applied_myth_protocol` 단일 enum 한계), D7(행성 지분 시장 `rule_type`), D9(비인간 캐릭터 ID, `CHAR-05/06`), D11(노에시스 분산 초점체 필드; `anchor_characters`가 `additionalProperties: false`라 불가)에 대한 결정 항목이 없다. GATE-1 목록(D-11 이후)에 추가 권고.
- **N9.** 문체 가이드 Q6/Q9: WU-02가 연표(Q7)·로고스 1호(Q9)를 `[제안]`으로 제시했으므로 가이드 잠정안("연도 미표기", "표기만 고정")과 충돌하지 않으나 GATE-1 승인 시 가이드를 갱신해야 한다.
- **N10.** 가이드 L173~L178 표: `CHAR-05`/`CHAR-06`, `CIV-*` 신규 어휘와 `Tier`·ID 노출 허용 화자 규칙을 승인 후 반영.

## 5. 후속 조치
- `REVISE`: B-1, B-2를 `writer-myth`(WU-03 작성자)와 `integrator`에 전달. `SendMessage`는 호출 측이 수행. 수정 후 스키마는 변경이 없으므로 재검증은 가이드·스펙 문구 확인으로 충분.
- 스키마 `1.0.0-rc.1` 자체는 현 상태로 동결 후보로 적합(구조적 결함 없음). 동결 전에 N1(`owner_entity_id` 패턴)·N8(결정 항목 추가)을 반영하면 GATE-1에서 WU-02와 충돌 없이 `1.0.0`으로 확정 가능.
- 본 감사자는 `reviews/canon/` 외 파일을 수정하지 않았다.

---

## 재검수 1 (revision cycle 1)

- **판정: `PASS`** (이전 Blocker B-1·B-2 해소, 신규 Blocker 없음)
- 검증: 스키마 메타 유효성, `story_state.json`(0.3.0) 검증, WU-04 예시 검증, 불량 샘플 18종(이번에는 `owner TRT-*`도 거부), WU-02 rev1 공보 20건 교차 검증(20/20 통과), 스펙·가이드 본문 대조를 재실행했다.

### 1. 이전 Blocker·교차 충돌 판정

| 항목 | 판정 | 근거 |
| :-: | :---: | :--- |
| B-1 가이드 ID 패턴 | **해소** | `style_guide.md:192` `^[A-Z]{3}-[0-9]{3}$`(접두 정확히 3자), L193 행성 패턴, L195 `CHAR-05/06`은 Q9 대기 표기. `{3,8}` 잔존 없음. |
| B-2 번호 정책 | **해소** | CONTRACT_SPEC 3.1 L30~L32: 전역 등기 원장 순번, `PRX-001` 결번, `ACN-nnn`, 차기 우주 원장 재시작(D-4). 스키마 예시(`PRX-002`, `ARK-014`)와 자기모순 해소. |
| X1 접두 | 해소 | WU-02가 `SGR-020`/`ARH-031`로 적합 |
| X2 번호 정책 | 해소 | 양 문서 일치 |
| X3~X5, X7, X8 | 해소 | WU-02 쪽 수정 확인 |
| X6 `owner` | 해소 | 스키마 L389~L393 `^(CIV-[A-Z0-9-]+|UNOWNED)$`, `owner TRT-*` 거부 확인. `CIV-*` 어휘표는 D-8로 대기 |
| X9 연도 | 해소 | 예시 YAML 2164·4500·`PROTO-SUM-04`, 가이드 Q8/§2.5 |
| X10 번호대 | WU-03 측 해소, WU-02 측 N-1 | 스펙 3.1·3.3이 지구 본체 `P03`(티어 없음), 임대 `P30`으로 명확화. WU-02가 구 예외 서술(`SOL-001-P03`)을 남겨 둠 → WU-02 보고서 N-1 |
| X11 D5/D7/D9/D11 | 해소(결정 항목화) | 스펙 D-11(다종 신화 enum), D-12(지분 시장 `rule_type`), D-13(CHAR-05/06), D-14(초점체) 신설, D-15(쓰기 권한 비준), D-16(status 어휘·첫 등장 `action`) 모두 GATE-1 대기 |

### 2. 확인 결과(요약)
- 스키마 Draft 2020-12 메타 유효, `story_state.json` 오류 0건(diff는 형식 버전 0.3.0과 `CHAR-04` `not_introduced`+`introduced_in_part: 3`뿐), WU-04 예시 오류 0건, 불량 샘플 18종 중 17종 거부(수락 1건은 스펙 3.3이 의도한 "빈 `resources` 허용, `asset_tier` 1").
- 문체 가이드: 시점 허용표(트랙 A={CHAR-01, CHAR-04}, 트랙 B={CHAR-01, CHAR-02})·카엘 3인칭·42-델타 비시점이 WU-02 rev1의 모듈별 POV와 전수 일치. 1-1 전제(만료 41일 전 → 만료·유예 10년 개시, 모듈 종료 값 기록)가 스펙 6A, 가이드 §4.3 예시·§8 Q1, WU-02 G-6과 일치. 카엘 "고유 서른넷/표준 예순 넘음"이 WU-02 §5.5와 일치.
- 스펙 6A 프런트매터 매핑이 가이드 §6.3의 `world_delta.*`와 대응(`from`은 이력용, `to`→`location_system_id`). 용어: `결어긋남` 변형 위반 0건(가이드 내 `결맞` 4건은 금지 목록·`결맞음` 설명·Q2 메타 서술).

### 3. 신규 비차단 노트
- **R1-1.** 스펙 3.3 "빈 `resources` → `asset_tier` 1"은 스키마가 강제하지 않는다(의미 규칙으로만 존재). S-08로 번호 부여 권고.
- **R1-2.** S-02에 "`dissolved_to_chaos` 자산은 합산에서 제외, `dissolve` 성계는 0"(WU-02 §3.0이 이미 사용)을 한 줄 명시하면 해석 충돌이 사라진다.
- **R1-3.** WU-02가 지구 임대를 `SOL-001-P03`으로 남겨 둔 것(WU-02 N-1)은 WU-02 측 수정 사항이며 WU-03 변경은 필요 없다. GATE-1 목록(D-15 쓰기 권한 비준, D-16 status 어휘, D-9 연도)은 이전과 같이 차단 사유가 아니다.

### 4. 후속 조치
- `PASS`: `integrator`·`rev-style`에 경로와 PASS 통보는 호출 측 수행. 스키마 `1.0.0-rc.1`은 GATE-1 동결 후보. 본 감사자는 `reviews/canon/` 외 파일을 수정하지 않았다.
