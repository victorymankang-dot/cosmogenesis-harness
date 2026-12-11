# 출판-게임 계약 명세 (CONTRACT_SPEC)

- 스키마: `contracts/world_delta.schema.json` — **v1.1.0** (JSON Schema Draft 2020-12; 하네스 v2.2 확장 포함, GATE-1 동결 2026-12-11)
- 상태: **동결(1.1.0)**. GATE-1 결정(`ops/decisions.yaml`)을 반영했다. 이후 변경은 rev-canon 승인과 변경 이력(§7) 기록을 거친다. 미결은 D-7(G1-036, WU-24 전 확정) 하나다.
- 작성: WU-03 `integrator` / 기준 정전: `lore/lore_bible.md`, `reviews/canon/WU-01_audit.md` 비차단 노트 #1·#3·#4·#9, `lore/briefs/part1_brief.md` Q1·Q3·Q6·Q8·Q12
- 용어: 기술 용어 `decoherence`는 모든 계약 산출물에서 `결어긋남`으로 통일한다(필드 식별자 `decoherence_stability`, `terminology_decoherence_verified`는 영문 식별자이므로 예외).

## 1. 목적

각 모듈(`WU-04`~`WU-23`) 말미의 범은하 인과 등기소 공보 내용을, 게이미피케이션 하네스가 소비할 수 있는 **기계 검증 가능한 세계 변동분(world delta)** 으로 고정한다. 소설 본문에서 서술한 항성계·행성 자산·문명 관계·앵커 캐릭터 상태 변화가 이 계약을 통해서만 게임 쪽으로 전달된다(단일 진실 공급원). 이 계약은 `ops/story_state.json`의 구조(`$defs/story_state`)도 함께 정의한다.

## 2. 파일 명명 규칙 (감사 #9 해소)

두 단계 파이프라인으로 **확정**한다.

| 단계 | 경로 | 작성·소유 | 내용 |
| :--- | :--- | :--- | :--- |
| 모듈 초안 | `contracts/drafts/WU-XX.events.yaml` | `writer-*` (모듈 집필자) | 해당 모듈 1건의 공보 델타. `source_metadata.wu_id`가 파일명의 `WU-XX`와 일치해야 함 |
| 부별 릴리스 | `contracts/release/partN_events.yaml` | `integrator` (WU-24~28) | 해당 부 4개 모듈 초안을 모듈 번호 순으로 병합한 계약팩 (N=1~5) |

- `WU-XX.events.yaml`은 **초안 전용**이며 게임 하네스는 읽지 않는다. 게임 하네스는 `contracts/release/partN_events.yaml`만 소비한다.
- 병합 규칙(WU-24~28에서 구체화): `systems_delta`/`planets_delta`/`character_state_updates`는 모듈 순서대로 이어 붙이고 동일 키는 뒤 모듈이 덮어쓴다. 릴리스 파일의 형식은 후속 WU에서 `modules: [ <world delta>, ... ]` 래퍼 여부를 확정한다 (G1-036 보류: WU-24 착수 전 확정).
- 예시 파일: `contracts/drafts/WU-04.events.yaml` (파일 머리 주석에 예시임을 명시. 공보 번호 일련번호 `0000`은 예시 전용으로 예약).

## 3. 정책

### 3.1 항성계 ID 형식과 번호 정책 (Q12)

- 형식: `^[A-Z]{3}-[0-9]{3}$` (접두 정확히 3자 대문자). **v1.0.0의 `{3,8}`에서 좁힘(파괴적 변경).** 4자 이상 접두(`SGRA`, `ARCH` 등)는 3자로 줄여 쓴다.
- **번호 = 전역 등기 원장 순번.** 일련번호는 접두와 무관하게 인류(및 이후 연합)의 **단일 등기 원장**에서 등기한 순서이며, 한 번 쓴 번호는 재사용하지 않고 `dissolve` 후에도 결번으로 유지한다. 접두는 기억용 3자 약어일 뿐 유일성을 보장하지 않는다.
  - 예: `SOL-001`(원장 1번), `PRX-002`(2번), `ARK-014`(14번, 2부 시점). 따라서 `PRX-001`은 **발급된 적 없는 결번**이다. 알파 켄타우리 AB를 등기한다면 접두 `ACN`에 그 시점의 다음 원장 번호(예: `ACN-003`)를 받는다.
  - 차기 우주(5부 말)는 원장이 새로 시작하므로 `KLP-001`처럼 번호가 1부터 다시 시작할 수 있다(우주 단위 원장). (G1-030 확정)
- 행성/자산 ID: `^[A-Z]{3}-[0-9]{3}-P[0-9]{2}$`. **`P01~P29` = 자연 천체 그 자체**(항성에서 가까운 순), **`P30~P99` = 그 위에 얹힌 등기 자산 단위**(임대 구역, 소행성대, 인공 구조물 등). 같은 항성계 안에서 번호는 재사용하지 않는다.
- 예약 위치 ID(항성계가 아님): `GAL-REG-HUB`, `RIM-UNASSIGNED`. 캐릭터 위치(`location_system_id`)에만 사용 가능(`location_ref`)이며 `systems_delta`에는 쓰지 않는다.
- 소유자 ID(`owner_entity_id`): `^(CIV-[A-Z0-9-]+|UNOWNED)$`만 허용한다. 조약 ID(`TRT-*`)나 임의 문자열은 거부된다. `CIV-*` 어휘는 8종 고정(G1-037, 정전 §4.3).

### 3.2 `time_dilation_factor` 방향과 범위 (Q1)

- 정의: `f = Δt_표준 / Δτ_국소` — **국소 시계 대비 표준 시계의 비**. 국소 시계가 느릴수록 `f > 1`.
- 범위: `0.01 ≤ f ≤ 10000.0` (v1.0.0 값 유지). `f < 1`은 국소 시계가 더 빠른 **시간 가속 영역**을 뜻한다.
- 주의: 의뢰 시 "≥ 1"이 제안되었으나 정전 3절의 허용 범위가 2부 `0.8~2.5`, 4부 `0.05~50.0`, 5부 `0.01~10,000.0`으로 1 미만을 포함하므로 **하한 1.0을 적용하면 정전과 충돌**한다. 따라서 하한은 0.01로 유지하고 부별 범위(정전 3절)는 rev-canon 감사에서 검사한다. (G1-031 확정)
- 환산: 속도 `f = γ`, 중력 `r_s/r = 1 − 1/f²`.

### 3.3 Sol 천체의 티어 부여 규칙 (Q6)

- `asset_tier`는 천체의 질량·크기가 아니라 **등기·임대된 경제 자산 단위**에 부여한다. 지구 같은 천체 전체에 단일 티어를 매기지 않는다.
- `planets_delta` 한 항목 = 한 개의 자산 단위. `asset_tier = max(resources[].tier)` (S-01). 각 자원의 `tier`는 `yield_per_cycle`이 정전 1.4 구간에 드는 값.
- 지구 본체는 자연 천체 `SOL-001-P03`이며 그 자체에는 티어를 매기지 않는다. **지구 궤도 임대는 `SOL-001-P30`**(`orbital_lease`)처럼 `P30~P99` 번호대의 자산 단위로 등기한다. 소행성대 광구·인공 구조물도 같은 번호대(`SOL-001-P31~`)를 쓴다. 천체 본체(`P01~P29`)를 `planets_delta`에 쓰는 경우는 그 천체 전체를 한 자산으로 개발·소유 등기할 때뿐이다. 1부에서는 Tier 1~2 자산으로 한정(brief 6.4). 자산이 `resources: []`(미결어긋남·미개발 상태)이면 `asset_tier`는 1로 둔다. (G1-033 확정)

### 3.4 공명 지수 (audit #3, Q3)

- `R_obs = Π(1 + α_k·D_k)^β`, `D_k ∈ [0,1]`, `α_k ∈ [0,1]`, `β ∈ (0,2]`(기본 1, "공명 증폭 지수").
- **`resonance_index = clamp(R_obs, 0, 10) = min(10, max(0, R_obs))`**. 원값은 선택 필드 `r_obs_raw`에 기록하며, 존재하면 `resonance_index = min(10, r_obs_raw)` (S-03).
- 정전 `lore_bible.md` §1.2에 이 한 줄과 `β`, `D_k` 범위를 반영했다(G1-032, v1.4).

### 3.5 티어↔산출량 및 유지세 (audit #4)

| 티어 | 산출량 구간(`yield_per_cycle`) | 기본 `L_ent` |
| :-: | :--- | :-: |
| 1 | 10 ≤ y < 100 | 5 |
| 2 | 100 ≤ y < 500 | 30 |
| 3 | 500 ≤ y < 2,000 | 150 |
| 4 | 2,000 ≤ y < 8,000 | 700 |
| 5 | 8,000 ≤ y ≤ 25,000 | 3,200 |

- 티어↔산출량 대응은 `resources[]` 항목에 `if/then`으로 **스키마가 강제**한다(구간은 반개구간이라 99.5처럼 구간 사이 값이 없다). 산출량 0(고갈)은 항목 삭제로 표현한다.
- 유지세 단위: `systems_delta[].entropy_levy_per_cycle`는 **항성계 단위** = 그 항성계에 등기된 전 자산의 티어 기본 `L_ent` 합(S-02), 상한 **50,000**. `planets_delta[].entropy_levy_per_cycle`(선택)는 **자산 단위**, 생략 시 티어 기본값, 상한 3,200. 유지세 할증·감면은 `market_rules_delta`(`entropy_tax_rate`)로 표현한다.

## 4. 의미 규칙 (JSON Schema로 표현 불가 → rev-canon/스크립트 감사 대상)

| ID | 규칙 |
| :-: | :--- |
| S-01 | `planets_delta[].asset_tier == max(resources[].tier)` (자원이 있을 때) |
| S-02 | `systems_delta[].entropy_levy_per_cycle` = 해당 항성계 등기 자산의 `L_ent` 합. `planets_delta`가 항성계의 일부만 담는 모듈에서는 누적 상태(`story_state` 기준)로 계산. 등기 자산이 없는 항성계의 유지세는 0. **`lease_status: dissolved_to_chaos`인 자산(및 `action: dissolve`로 말소된 항성계의 자산)은 합계에서 제외** (스키마상 말소 값은 자산의 `lease_status: dissolved_to_chaos`, 항성계의 `action: dissolve`) |
| S-08 | `resources`가 빈 배열인 자산은 `asset_tier: 1` (3.3, 미결어긋남·미개발 상태) |
| S-03 | `r_obs_raw`가 있으면 `resonance_index == min(10, r_obs_raw)` |
| S-04 | `planet_id`의 항성계 접두는 `system_id`와 일치 |
| S-05 | `source_metadata.wu_id`는 파일명 `WU-XX`와 일치, `part`/`module_code`는 board의 WU 항목과 일치 |
| S-06 | `time_dilation_factor`와 `decoherence_stability`는 정전 3절 해당 부 범위 안 (`PROTO-GEN-01` 점화 직후 공보에는 부팅 후 값을 기록, audit #5) |
| S-07 | 캐릭터 `status=not_introduced`는 `introduced_in_part`가 현재 `part`보다 클 때만 사용. 도입 시점 모듈에서 `active` 등으로 전이 |
| S-09 | `story_state.registered_systems`에 아직 없는 항성계가 `systems_delta`에 나올 때 `action`은 `register` 또는 `collapse_warning`만 허용한다. 성계 `status` 어휘는 현행 7종으로 충분하며 추가하지 않는다(G1-041) |
| S-10 | `applied_myth_protocols`가 있으면 `applied_myth_protocol == applied_myth_protocols[0]`(G1-038). `tools/harness.py validate`가 검사한다 |

## 5. 필드 참조표

### 5.1 루트
| 필드 | 필수 | 타입/제약 | 설명 |
| :--- | :-: | :--- | :--- |
| `schema_version` | O | const `"1.1.0-rc.1"` | 계약 버전 |
| `source_metadata` | O | object | 출처·공보 메타 |
| `systems_delta` | O | array | 항성계 변동 |
| `planets_delta` | O | array | 행성·자산 변동 |
| `civilization_relations` | O | array | 조약·관계 |
| `market_rules_delta` | - | array | 경제 규칙 패치 |
| `character_state_updates` | O | array | 앵커 캐릭터 상태 |
| `invariants_check` | O | object | 불변식 자기 확인(전부 `true`) |

### 5.2 `source_metadata`
| 필드 | 제약 |
| :--- | :--- |
| `wu_id` | `^WU-(0[1-9]\|[12][0-9]\|30)$` |
| `part` | 정수 1~5 |
| `module_code` | `^[1-5]-[1-4]$` |
| `timeline_year_earth` / `timeline_year_local` | number (1-1 = 2164년, 서기 연도는 `timeline_year_earth`에만, G1-011) |
| `gazette_notice_id` | `^GAZ-P[1-5]-M0[1-4]-[0-9]{4}$` |
| `gazette_satire_text` | 문자열, 최소 20자 |

### 5.3 `systems_delta[]`
| 필드 | 필수 | 제약 |
| :--- | :-: | :--- |
| `system_id` | O | `^[A-Z]{3}-[0-9]{3}$` |
| `name` | O | 비어 있지 않은 문자열 |
| `action` | O | `register, update, lockdown, collapse_warning, genesis_boot, dissolve` |
| `coordinates_ly` | - | number[3] |
| `time_dilation_factor` | O | 0.01~10000.0, 방향은 3.2 |
| `decoherence_stability` | O | 0.0~1.0 (σ_d) |
| `resonance_index` | O | 0.0~10.0, clamp(R_obs) |
| `r_obs_raw` | - | ≥ 0, 클램프 전 원값 |
| `entropy_levy_per_cycle` | O | 0~50000, 항성계 단위 |
| `applied_myth_protocol` | O | `NONE, PROTO-GEN-01 … PROTO-VED-07` (`$defs/myth_protocol`) |
| `applied_myth_protocols` | - | 프로토콜 2개 이상, 중복·`NONE` 불가, 첫 원소 = 주 프로토콜(S-10) |

### 5.4 `planets_delta[]`
| 필드 | 필수 | 제약 |
| :--- | :-: | :--- |
| `planet_id` | O | `^[A-Z]{3}-[0-9]{3}-P[0-9]{2}$` |
| `system_id` | O | 항성계 ID |
| `name` | O | 문자열 |
| `asset_tier` | O | 정수 1~5 (S-01) |
| `ownership_layer` | O | `system_governance, planetary_development, orbital_lease, uncollapsed_commons` |
| `owner_entity_id` | O | `^(CIV-[A-Z0-9-]+\|UNOWNED)$` (`TRT-*` 거부) |
| `lease_status` | O | `active, grace_period, debt_default, dissolved_to_chaos` |
| `genesis_debt_balance` | - | ≥ 0 |
| `entropy_levy_per_cycle` | - | 0~3200, 자산 단위 |
| `resources[]` | O | `resource_code` `^RES-[A-Z0-9_]+$`, `tier` 1~5, `yield_per_cycle` 티어 구간(3.5) |

### 5.5 `civilization_relations[]` (v1.0.0 변경 없음)
`treaty_id` `^TRT-[A-Z0-9-]+$`, `parties` 문자열 ≥2개, `relation_state` (`hostile_dark_forest, asymmetric_truce, resonance_pact, chrono_tribute, poly_genesis_union`), `asymmetric_observation_bonus` 0~5, `protocol_code` 선택.

### 5.6 `market_rules_delta[]`
`rule_id` `^RULE-[A-Z0-9-]+$`, `scope_system_id` 항성계 ID 또는 `GLOBAL`(신규), `rule_type` (`chrono_exchange_rate, entropy_tax_rate, debt_clawback_multiplier, open_genesis_license, warp_toll_rate, terraforming_subsidy, share_market`), `parameter_value` number, `notes` 선택.

### 5.7 `character_state_updates[]`
| 필드 | 필수 | 제약 |
| :--- | :-: | :--- |
| `character_id` | O | `^CHAR-[0-9]{2}$` |
| `location_system_id` | O | 항성계 ID 또는 `GAL-REG-HUB`/`RIM-UNASSIGNED` |
| `status` | O | `not_introduced, active, time_dilated, missing, deceased, transcended` |
| `introduced_in_part` | `not_introduced`일 때 O | 정수 1~5 |
| `proper_time_delta_years` | - | number |

### 5.8 `ops/story_state.json` (`$defs/story_state`)
최상위: `project, schema_version(형식 버전), active_phase, current_part(0~5), last_merged_wu, canonical_terminology{decoherence: "결어긋남"}, anchor_characters[], registered_systems[], completed_module_summaries[]`(각 항목 `wu_id`, `summary` ≤500자). `anchor_characters[]`는 위의 `character_status`·`location_ref`를 공유하며 `introduced_in_part`를 가진다. 검증은 `{"$ref": ".../world_delta.schema.json#/$defs/story_state"}`로 수행한다.

## 6. 검증 규칙 요약
1. JSON Schema 검증(이 문서의 제약 전체). 실패 시 병합 거부.
2. 의미 규칙 S-01~S-07은 rev-canon 감사 체크리스트로 수행. 스크립트화는 후속 WU.
3. `invariants_check` 3개 필드는 `true`여야 하며 거짓 자기 선언 시 감사 반려.
4. 음수 금지: 자원 산출량·부채·유지세·보너스 모두 0 이상(산출량은 ≥10).

## 6A. 원고 프런트매터 → `events.yaml` 매핑

`lore/style_guide.md` §6.3의 `world_delta.*` 프런트매터는 `writer-*`의 **문학 측 진술**이고, `writer-sci`가 `contracts/drafts/WU-XX.events.yaml`을 만들 때의 근거다. 정본은 `events.yaml`이며 둘이 다르면 `rev-canon`이 판정한다.

| 프런트매터 필드 | 변환 대상(`events.yaml`) | 규칙 |
| :--- | :--- | :--- |
| `id` | `source_metadata.wu_id` | 동일 값. 파일명 `WU-XX`와도 일치(S-05) |
| `part`, `module_code` | `source_metadata.part`, `.module_code` | 동일 값 |
| `world_delta.gazette_notice_id` | `source_metadata.gazette_notice_id` | 동일 값. 예시·템플릿에서는 일련번호 `0000`만 사용(실제 번호와 충돌 방지) |
| `world_delta.events_file` | (파일 위치) | 반드시 `contracts/drafts/WU-XX.events.yaml` |
| `systems` | `systems_delta[].system_id` | 본문에 등장한 시스템 중 상태가 변한 것만 `systems_delta`에 등재 |
| `world_delta.tier_claims[]` `{ref,text,tier}` | `planets_delta[].asset_tier`, `resources[].tier` | `tier` 값이 해당 자산의 `resources[].tier`로, 그중 최댓값이 `asset_tier`(S-01). `yield_per_cycle`은 `writer-sci`가 해당 티어 구간(3.5) 안에서 정한다. 본문에는 수치를 쓰지 않는다 |
| `world_delta.sigma_d_claims[]` `{system,value,ref}` | `systems_delta[].decoherence_stability` | `system` → `system_id`, `value` → σ_d. **모듈 종료 시점 값**을 기록하고 일시 저점은 공보 풍자문에만 서술(S-06) |
| `world_delta.character_moves[]` `{id,from,to,ref}` (+ 선택 `status`, `proper_time_delta_years`) | `character_state_updates[]` `{character_id, location_system_id, status, proper_time_delta_years}` | `id` → `character_id`, **`to` → `location_system_id`**(`from`은 이력용이며 계약에 없음). `from`/`to`는 `location_ref` 어휘(`^[A-Z]{3}-[0-9]{3}$` 또는 `GAL-REG-HUB`/`RIM-UNASSIGNED`). `status` 생략 시 직전 상태 유지가 아니라 `active`로 기록 |
| `world_delta.new_entities_requested[]` | (직접 대응 없음) | 새 `system_id`·`CHAR-*`·`CIV-*`·`RES-*` 요청. `rev-canon`이 승인하면 승인 기록을 `reviews/canon/WU-XX_audit.md`에 남기고, 승인 후에만 `events.yaml`에 사용한다. 승인 전 ID 사용은 Blocker |
| `protocols` | `systems_delta[].applied_myth_protocol` | 주 프로토콜 1개. 결합 성계는 `applied_myth_protocols`(G1-038, S-10) |
| `seam.*` | (대응 없음) | 계약 범위 밖. 문학 측 이음매 |
| `foreshadow_protocols`, `pov`, `characters`, `footnotes` 등 | (대응 없음) | 계약 범위 밖 |

## 7. 변경 이력 (WU-01 `1.0.0` → `1.0.0-rc.1`)

| # | 변경 | 호환성 | 근거 |
| :-: | :--- | :-: | :--- |
| 1 | `schema_version` const `1.0.0` → `1.0.0-rc.1`, `$id`에 버전 경로 추가 | **파괴적** (기존 파일 없음, 영향 0) | 버전 표기 |
| 2 | 캐릭터 `status`에 `not_introduced` 추가, `introduced_in_part` 신설(해당 상태에서 필수) | 호환(추가) | audit #1 |
| 3 | `story_state`의 `introduced_part3` 폐기 → `not_introduced` + `introduced_in_part: 3`; story_state 형식 `0.2.1`→`0.3.0` | **파괴적**(story_state 한정) | audit #1, 서사 사실 불변 |
| 4 | `resonance_index` = clamp(R_obs,0,10) 정의, `r_obs_raw` 선택 필드 추가 | 호환 | audit #3, Q3 |
| 5 | `resources[].tier`↔`yield_per_cycle` 구간 `if/then` 강제, 산출량 하한 10 | **파괴적**(0 및 구간 불일치 값 거부) | audit #4 |
| 6 | `entropy_levy_per_cycle` 항성계 단위 명문화 + 상한 50000, 자산 단위 선택 필드 신설(상한 3200) | 호환(상한 추가는 사실상 제한) | audit #4 |
| 7 | `time_dilation_factor` 방향 정의 `Δt_표준/Δτ_국소` 명문화(범위 유지) | 호환 | Q1 |
| 8 | 시스템 ID `{3,8}` → 정확히 3자; 행성 ID 동일 | **파괴적** | Q12 |
| 9 | 위치 ID에 `GAL-REG-HUB`, `RIM-UNASSIGNED` 예약 값 허용 (`location_ref`) | 호환 | story_state 정합 |
| 10 | `market_rules_delta.scope_system_id`: 항성계 ID 또는 `GLOBAL` 검증 추가 | **파괴적**(임의 문자열 거부) | 정합 |
| 11 | `$defs`(system_id, planet_id, location_ref, character_status, resource_entry, story_state 등) 도입 | 호환 | 재사용 |
| 12 | 파일 명명 규칙 확정(2절) | 문서 | audit #9, Q8 |
| 13 | `owner_entity_id`를 `^(CIV-[A-Z0-9-]+\|UNOWNED)$`로 강화 (`TRT-*` 등 거부) | **파괴적** | 리뷰 REVISE (WU-03 audit X6/N1) |
| 14 | 번호 정책을 전역 등기 원장 순번으로 수정, 행성 번호대 P01~P29/P30~P99 규칙·예시 정합, 프런트매터 매핑(6A) 추가 | 문서 | 리뷰 REVISE (B-2, N4) |
| 15 | S-02 수정: `dissolved_to_chaos` 자산·`dissolve` 항성계 자산은 유지세 합계에서 제외 | 문서 | rev-canon 비차단 노트 |
| 16 | 의미 규칙 S-08 신설: `resources: []`이면 `asset_tier: 1` | 문서 | rev-canon 비차단 노트(N1) |

### 7A. 하네스 v2.2 확장 (`1.0.0-rc.1` → `1.1.0-rc.1`)

| # | 변경 | 호환성 | 근거 |
| :-: | :--- | :-: | :--- |
| 17 | `schema_version` const `1.0.0-rc.1` → `1.1.0-rc.1` (GATE-1 통과 시 `1.1.0` 동결) | **파괴적**(버전 표기) | 하네스 v2.2 |
| 18 | `systems_delta[]`·story_state `registered_systems[]`에 선택 필드 `quantum_field_regime`(`uncollapsed_fluctuation`/`standard_vacuum`/`tuned_symmetry`/`casimir_harvest`) 추가 | 호환(추가) | lore_bible §1.4-B |
| 19 | 같은 위치에 선택 필드 `warp_corridor_status`(`uncharted`/`provisional_bubble`/`stabilized_lane`/`metric_turbulence`) 추가 | 호환(추가) | lore_bible §1.4-C |
| 20 | `planets_delta[]`에 선택 필드 `terraforming_index`(0.0~1.0) 추가 | 호환(추가) | lore_bible §1.4-A |
| 21 | `market_rules_delta[].rule_type`에 `warp_toll_rate`, `terraforming_subsidy` 추가 | 호환(추가) | 하네스 v2.2 |
| 22 | `source_metadata`에 선택 필드 `advisory_reviews_applied`(`rev-sagan`/`rev-hawking`/`rev-feynman`) 추가 | 호환(추가) | 3인 자문 서브에이전트 |
| 23 | `quantum_field_regime` 값 `casimir_harvest` → `casimir_cavity` (에너지 추출 구역 → 결어긋남 차폐 구역) | **파괴적**(기존 파일 없음, 영향 0) | GATE-1 V-1 자문 판정(rev-feynman) |

### 7B. 하네스 v2.3 확장 (story_state 형식 `0.4.0` → `0.5.0`)

| # | 변경 | 호환성 | 근거 |
| :-: | :--- | :-: | :--- |
| 24 | `$defs/story_character` 분리, 선택 필드 `faction`(`^CIV-[A-Z0-9-]+$`) 추가 | 호환(추가) | v2.3 12인 로스터 |
| 25 | story_state에 선택 배열 `supporting_characters`(CHAR-05~) 추가 | 호환(추가) | v2.3 |
| 26 | `canonical_terminology.myth_protocol_definition` 선택 필드 추가 | 호환(추가) | v2.3 구전 ECC |
| 27 | 문명 ID 정렬: `CIV-HUMAN-RIM`→`CIV-RIM-FED`, `CIV-DEEPTIME`→`CIV-DEEP-TIME`, `CIV-POLYGEN`→`CIV-POLY-GENESIS` | 문서(어휘) | v2.3 정전 |

### 7C. 프랙털 확장 (`civilization_relations` 선택 필드, 버전 표기 유지)

| # | 변경 | 호환성 | 근거 |
| :- | :- | :- | :- |
| 28 | `civilization_relations[].coalition_governance_tier` 선택 필드 추가. 값: `terrestrial_bloc`, `system_charter`, `rim_federation`, `open_genesis_alliance`, `whole_spacetime_coalition` | 비파괴(선택 필드, 기존 계약 그대로 유효) | 확장 문서 §5, 결정 G1-060 |

### 7D. GATE-1 동결 (`1.1.0-rc.1` → `1.1.0`, 2026-12-11)

| # | 변경 | 호환성 | 근거 |
| :-: | :--- | :-: | :--- |
| 29 | `schema_version` const `1.1.0-rc.1` → `1.1.0`, `$id` 경로 `v1.1.0` | **파괴적**(버전 표기, 기존 초안 1건 갱신) | GATE-1 |
| 30 | `$defs/myth_protocol` 분리, `systems_delta[]`에 선택 필드 `applied_myth_protocols` 추가 | 호환(추가) | G1-038 |
| 31 | `market_rules_delta[].rule_type`에 `share_market` 추가 | 호환(추가) | G1-039 |
| 32 | 의미 규칙 S-09(첫 등장 action)·S-10(결합 프로토콜) 추가 | 문서(감사) | G1-041, G1-038 |

## 8. GATE-1 결정 반영표 (2026-12-11)

이전 `[GATE-1 결정 필요]` 항목 D-1~D-16의 처리 결과다. 결정 원문은 `ops/decisions.yaml`.

| ID | 항목 | 결과 | 결정 |
| :-: | :--- | :--- | :-: |
| D-1 | `time_dilation_factor` 하한 | 0.01 유지, `f<1` = 시간 가속 구역(§3.2) | G1-031 |
| D-2 | `β`·`D_k`·clamp 정전 반영 | 정전 §1.2 반영(§3.4) | G1-032 |
| D-3 | Sol 천체 티어 | 지구 본체 티어 없음, 궤도 임대 Tier 2(§3.3) | G1-033 |
| D-4 | 성계 번호 정책 | 접두 3자 + 전역 원장 순번, `PRX-001` 결번, 차기 우주 `KLP-001`(§3.1) | G1-030 |
| D-5 | 유지세 상한 | 항성계 50,000·자산 3,200, 5부 데이터 후 재검토(§3.5) | G1-034 |
| D-6 | 산출량 하한 | 10 미만 불허, 고갈 자원은 항목 삭제(§3.5) | G1-035 |
| D-7 | 부별 릴리스 파일 형식 | **보류**: WU-24 착수 전 확정 | G1-036 |
| D-8 | 소유 계층·문명 ID 어휘 | 정전 §4.3 계약 어휘 반영 | G1-037 |
| D-9 | 기준 연도 | 1-1 = 2164년, `timeline_year_earth` 전용 | G1-011 |
| D-10 | `PROTO-GEN-01` 부팅값 기록 시점 | 1.1.0-rc.1에서 해소(부팅 후 값, S-06) | — |
| D-11 | 다종 신화 결합 표현 | `applied_myth_protocols` 배열 신설(§5.3, S-10) | G1-038 |
| D-12 | 지분 시장 `rule_type` | `share_market` 추가(§5.6) | G1-039 |
| D-13 | 비인간 앵커 등록 | v2.3 12인 로스터로 해소 | G1-005 |
| D-14 | 노에시스 분산 초점체 필드 | 추가하지 않음, 주 초점체 위치만 기록 | G1-042 |
| D-15 | `contracts/` 쓰기 권한 | WU-03 사후 승인, `integrator` 권한에 `contracts/` 추가 | G1-040 |
| D-16 | 성계 상태 어휘·첫 등장 action | 어휘 추가 없음, 첫 등장 `register`·`collapse_warning`(S-09) | G1-041 |
