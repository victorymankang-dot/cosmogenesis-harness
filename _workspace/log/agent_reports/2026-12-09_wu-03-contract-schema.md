# 서브에이전트 보고 — WU-03 contract schema

- 모델: sonnet
- 첫 스폰: 2026-12-09T16:11:43.701Z
- 보고 수: 3

> 에이전트가 작업을 마칠 때 오케스트레이터에게 보낸 최종 보고 원문입니다. 산출물 본체(원고·공보·리뷰·핸드오프)는 각 폴더에 있습니다.

## 보고 1 (2026-12-09T16:14:35.850Z)

WU-03 계약 스키마 작업 완료. 한 가지 결정을 요청드립니다. 지시하신 `time_dilation_factor` "≥ 1"은 정전 lore_bible §3과 충돌하여 하한 0.01을 유지했습니다 (아래 GATE-1 D-1).

**변경 파일 (모두  아래)**
- contracts/world_delta.schema.json (수정)
- ops/story_state.json (수정)
- contracts/CONTRACT_SPEC.md (신규, 한국어)
- contracts/drafts/WU-04.events.yaml (신규, 머리 주석에 예시 전용 명시, 공보번호 GAZ-P1-M01-0000)
- 검증 스크립트: /private/tmp/claude-501/s/505723631245/scratchpad/validate.py (리포 밖)
- 검증 출력: /private/tmp/claude-501/s/505723631245/scratchpad/validate_output.txt
- 보조 스크립트: /private/tmp/claude-501/s/505723631245/scratchpad/gen_schema.py (스키마 1차 생성용)
- git은 실행하지 않았고 style_guide.md는 건드리지 않았습니다.

**스키마 버전**
- `schema_version` const `1.0.0-rc.1`, $id `.../contracts/v1.0.0-rc.1/world_delta.schema.json`, Draft 2020-12 유지.
- ops/story_state.json 자체의 형식 버전은 0.2.1 → 0.3.0.

**노트·질문별 변경**
- **audit #1**
  - 캐릭터 status enum에 `not_introduced`를 추가했습니다.
  - `introduced_in_part`(1~5)를 신설했고, status가 `not_introduced`이면 필수로 if/then 강제합니다.
  - story_state의 CHAR-04는 `introduced_part3` → `not_introduced` + `introduced_in_part: 3`으로 바꿨습니다. 서사 사실은 그대로입니다.
- **audit #3 / Q3**: `resonance_index = clamp(R_obs, 0, 10) = min(10, max(0, R_obs))`로 정의했습니다. 선택 필드 `r_obs_raw`를 추가했고, 있으면 `resonance_index = min(10, r_obs_raw)`여야 합니다 (S-03). β ∈ (0,2] 기본 1, D_k·α_k ∈ [0,1]을 명세에 적었습니다. 정전 본문 반영은 제 권한 밖이라 D-2로 올렸습니다.
- **audit #4**
  - 티어↔산출량 대응을 resources 항목의 if/then으로 스키마가 강제합니다. 구간은 반개구간이라 구간 사이 값(99.5 등)이 없고, Tier 5만 상한 25000을 포함합니다.
  - 산출량 하한은 10으로 올렸습니다. 고갈 자원은 항목 삭제로 표현합니다.
  - `entropy_levy_per_cycle`은 항성계 단위로 명문화했습니다. 값은 등기 자산의 티어 기본 L_ent(5/30/150/700/3200) 합이고, 상한은 50000입니다.
  - 자산 단위 선택 필드를 신설했습니다 (상한 3200, 생략 시 티어 기본값).
  - `asset_tier = max(resource tier)` (S-01)와 유지세 합계 (S-02)는 스키마로 표현할 수 없어 의미 규칙으로 문서화했습니다.
- **Q1**: `time_dilation_factor = Δt_표준/Δτ_국소`로 정의했습니다 (국소 시계가 느릴수록 > 1). 범위는 0.01~10000을 유지했습니다. 정전 §3이 2부 0.8~, 4부 0.05~, 5부 0.01~로 1 미만을 허용하므로 하한 1.0을 두면 정전과 충돌합니다. `f<1`은 시간 가속 영역으로 정의했습니다.
- **Q6**: `asset_tier`는 천체가 아니라 등기·임대된 경제 자산 단위에 부여합니다. 지구는 `SOL-001-P03` 궤도 임대 등으로 표현합니다. P01~P29는 자연 천체, P30~P99는 소행성대·인공 구조물·임대 단위입니다.
- **Q12**
  - 시스템 ID는 `^[A-Z]{3}-[0-9]{3}$`, 행성 ID는 `^[A-Z]{3}-[0-9]{3}-P[0-9]{2}$`입니다.
  - 일련번호는 등기 순서이며 재사용하지 않습니다.
  - `PRX-001`은 알파 켄타우리 AB 후보로 미할당 예약, `PRX-002`는 프록시마입니다.
  - `GAL-REG-HUB`와 `RIM-UNASSIGNED`는 위치 전용 예약 ID로 허용했습니다 (`location_ref`).
  - `market_rules_delta.scope_system_id`는 시스템 ID 또는 `GLOBAL`로 검증합니다.
- **audit #9 / Q8**
  - 모듈 초안은 `contracts/drafts/WU-XX.events.yaml`(writer 작성), 부별 릴리스는 `contracts/release/partN_events.yaml`(integrator, WU-24~28)로 확정했습니다. 게임 하네스는 release만 읽습니다.
  - `$defs`에 story_state 정의도 추가해 `ops/story_state.json`이 스키마로 검증됩니다.

**파괴적 변경 (CONTRACT_SPEC §7에 12개 항목으로 전부 기록)**
- `schema_version` const 변경
- 시스템·행성 ID 접두 `{3,8}` → 정확히 3자
- 산출량 하한 10과 티어 구간 강제
- `scope_system_id` 검증 추가
- story_state의 `introduced_part3` 폐기

기존 events 파일이 없어 영향은 없습니다.

**검증 출력** (`/private/tmp`에서 `.venv/bin/python -I`로 실행, 마지막 줄 `ALL EXPECTATIONS MET`)
```
schema meta-valid
[OK] WU-04.events.yaml (example): valid
[OK] ops/story_state.json: valid
[OK] negative resource yield: rejected (-5 < min 10)
[OK] negative genesis_debt: rejected
[OK] tier 6: rejected (asset_tier, resource tier 둘 다)
[OK] sigma_d 1.1: rejected
[OK] bad system id (sol-1) / SOLAR-001: rejected
[OK] tier2 with yield 60: rejected
[OK] resonance_index 11 / levy 60000 / old schema_version 1.0.0: rejected
[OK] not_introduced w/o introduced_in_part: rejected
[OK] legacy status introduced_part3 (이벤트·story_state 양쪽): rejected
[OK] S-01 / S-02 / S-03 의미 규칙 위반: rejected (스크립트 내 별도 검사)
[OK] clamp 사례 r_obs_raw 16 → resonance_index 10: valid
ALL EXPECTATIONS MET
```

**GATE-1 결정 필요** (CONTRACT_SPEC §8에 D-1~D-10으로 수록)
- **D-1** `time_dilation_factor` 하한을 0.01로 유지할지(제안), 정전 수정과 함께 1.0으로 올릴지.
- **D-2** lore_bible에 β, D_k 범위, clamp 한 줄 추가 (audit #2·#3).
- **D-3** Sol 자산 단위 티어와 P30~P99 번호 정책.
- **D-4** 접두 3자 확정과 PRX-001 예약.
- **D-5** 유지세 상한 50000 / 3200.
- **D-6** 산출량 하한 10, 고갈은 항목 삭제.
- **D-7** `partN_events.yaml` 병합 포맷(단일 델타 vs 모듈 배열 래퍼)과 충돌 규칙.
- **D-8** ownership_layer, lease_status, CIV-HUMAN-UN 정의를 정전에 추가 (audit #8).
- **D-9** timeline_year 기준 연도 (brief Q7).
- **D-10** PROTO-GEN-01 부팅값(0.30) 기록 시점 (audit #5).

**참고**
- 의미 규칙 S-01~S-07은 스키마로 강제되지 않고 rev-canon 또는 스크립트 감사 대상입니다. S-01~S-03만 제 검증 스크립트에 구현했고 S-04~S-07은 문서화에 그쳤습니다.
- 예시 YAML의 수치는 part1_brief §6의 [제안]값입니다. 정전이 아니며 병합 대상도 아닙니다.

## 보고 2 (2026-12-09T16:33:33.427Z)

WU-03 REVISE 사이클 1 수정 완료. 수정한 파일은 지정된 4개뿐이고 lore/style_guide.md는 건드리지 않았습니다. 검증은 전부 통과했습니다.

**항목별 변경**
1. **번호 정책 (CONTRACT_SPEC §3.1, 스키마 `$defs/system_id` 설명)**
   - 3자 접두는 유지했습니다.
   - 번호는 전 우주 단일 등기 원장 순번으로 바꿨습니다. 접두와 무관하고, 재사용하지 않으며, `dissolve` 후에도 결번으로 둡니다.
   - SOL-001, PRX-002, ARK-014는 이 정책과 모두 정합합니다.
   - `PRX-001`은 발급된 적 없는 결번입니다. 알파 켄타우리 AB는 `ACN-nnn`(예: `ACN-003`)을 받습니다.
   - 차기 우주는 원장이 재시작되어 `KLP-001`이 됩니다.
   - 변경 이력(§7)과 D-4도 같은 내용으로 고쳤습니다.
2. **소유자 ID 강화**
   - 스키마에 `$defs/owner_entity_id`를 신설했습니다. 패턴은 `^(CIV-[A-Z0-9-]+|UNOWNED)$`이고 `planets_delta[].owner_entity_id`가 이를 참조합니다.
   - `TRT-*`와 임의 문자열은 이제 거부됩니다. 스펙 §3.1, §5.4, §7(#13)을 갱신했습니다.
3. **행성 번호대 모순 해소**
   - `P01~P29`는 자연 천체 그 자체이고 `P30~P99`는 그 위의 등기 자산 단위(임대·소행성대·인공 구조물)로 정했습니다.
   - 지구 본체는 `SOL-001-P03`이며 티어가 없습니다.
   - 지구 궤도 임대는 `SOL-001-P30`, 소행성대 광구는 `SOL-001-P31`입니다.
   - `resources: []`이면 `asset_tier`는 1로 둡니다 (§3.3).
   - 스펙 §3.1, §3.3과 예시를 이 규칙에 맞췄습니다.
4. **WU-04 예시**
   - 머리 주석을 "예시 전용 / 복사 금지"로 강화했습니다.
   - `timeline_year_earth`와 `timeline_year_local`을 2164로, `genesis_debt_balance`를 4500(P30)으로, `applied_myth_protocol`을 `PROTO-SUM-04`로 WU-02에 맞췄습니다. 승인 전까지 미확정임(D-9)을 주석에 적었습니다.
   - P30(Tier 2) + P31(Tier 1)이라 유지세 35는 그대로입니다 (S-02).
5. **프런트매터 매핑 (신규 §6A)**
   - `id`, `part`, `module_code`, `gazette_notice_id`, `events_file`은 같은 값으로 매핑합니다.
   - `tier_claims`는 `resources[].tier`에서 `asset_tier = max`로 연결하고 yield는 writer-sci가 정합니다.
   - `sigma_d_claims`는 `decoherence_stability`이며 모듈 종료 시점 값을 기록합니다.
   - `character_moves`는 `character_state_updates[]`로 매핑합니다. `to`는 `location_system_id`로, `id`는 `character_id`로 가고 `from`은 계약에 대응이 없습니다. 선택 필드 `status`, `proper_time_delta_years`를 허용하고 `from`/`to`는 `location_ref` 어휘를 씁니다.
   - `new_entities_requested`는 rev-canon 승인 후에만 사용합니다. 승인 기록은 `reviews/canon/WU-XX_audit.md`에 남깁니다.
   - `protocols`는 `applied_myth_protocol`로, `seam`·`pov` 등은 계약 범위 밖으로 정리했습니다.
6. **감사 노트 추가 반영**
   - S-02에 "등기 자산이 없는 항성계의 유지세는 0"을 추가했습니다 (N3).
   - 공보 번호 일련번호 `0000`은 예시 전용임을 §6A에 적었습니다.
   - 스키마 버전은 `1.0.0-rc.1` 그대로입니다. 구조 변경은 `owner_entity_id` 패턴 하나뿐입니다.

**검증 출력** (`/private/tmp`에서 `.venv/bin/python -I` 실행, 전문은 `/private/tmp/claude-501/s/505723631245/scratchpad/validate_output.txt`)
- 유효로 판정된 것은 WU-04 예시, `ops/story_state.json`, clamp 사례(`r_obs_raw` 16 → `resonance_index` 10) 3건입니다.
- 신규 `TRT-POLYGEN-01` 소유자 케이스는 `'TRT-POLYGEN-01' does not match '^(CIV-[A-Z0-9-]+|UNOWNED)$'`로 거부됐습니다.
- 임의 문자열 `humans` 소유자도 같은 패턴으로 거부됐습니다.
- 기존 거부 케이스(음수 산출량·부채, 티어 6, σ_d 1.1, 불량 시스템 ID, 티어↔산출량 불일치, 구 `schema_version`, `introduced_part3` 등)와 의미 규칙 S-01~S-03 위반도 모두 거부됐습니다.
- 마지막 줄은 `ALL EXPECTATIONS MET`입니다.

**갱신된 GATE-1 D 목록** (CONTRACT_SPEC §8)
- D-1 `time_dilation_factor` 하한 0.01 유지(정전 2·4·5부가 1 미만 포함)
- D-2 정전에 β, D_k, clamp 한 줄 추가
- D-3 Sol 자산 단위 티어 / P01~P29 천체, P30~P99 자산 번호대 (수정)
- D-4 전역 등기 원장 순번, `PRX-001` 결번, `ACN-nnn`, `KLP-001` 재시작 (수정)
- D-5 유지세 상한 50,000 / 3,200
- D-6 산출량 하한 10, 고갈은 항목 삭제
- D-7 `partN_events.yaml` 릴리스 포맷
- D-8 `ownership_layer`, `lease_status`, `CIV-*` 어휘표 정전 추가
- D-9 타임라인 기준 연도 (예시는 2164로 정렬했으나 미확정)
- D-10 부팅값 0.30 기록 시점
- **D-11 (신규)** 다종 신화 결합: `applied_myth_protocol` 단일 enum → 배열 필드 신설 여부
- **D-12 (신규)** 지분 시장용 `rule_type` 추가
- **D-13 (신규)** `CHAR-05`/`CHAR-06` 등록
- **D-14 (신규)** 노에시스 분산 초점체: 현행은 `CHAR-02.location` = 서지안 동행 주 초점체 위치
- **D-15 (신규)** 쓰기 권한 비준: WU-03이 `contracts/` 루트와 `drafts/`를 어느 에이전트의 `allowed_write_paths` 밖에 작성했으므로 `integrator`/`writer-sci` 명세 개정 또는 소유 승인 필요
- **D-16 (신규)** 성계 `status` 어휘 확장과 첫 등장 시스템의 `action` 허용값 명문화

변경 파일 (경로는 모두  아래):
- contracts/world_delta.schema.json
- contracts/CONTRACT_SPEC.md
- contracts/drafts/WU-04.events.yaml
- (ops/story_state.json은 이번 사이클에서 변경 없음)

**참고:** 현재 `lore/style_guide.md`는 시스템 ID 패턴이 `{3,8}`로 남아 있고 예시 공보 번호도 0001입니다 (감사 B-1, G-15). 제 권한 밖이므로 writer-myth가 고쳐야 합니다.

## 보고 3 (2026-12-09T16:49:33.711Z)

S-08 신설과 S-02 수정 모두 CONTRACT_SPEC.md에 반영했고, validate.py 최종 줄은 `ALL EXPECTATIONS MET`입니다. 수정한 파일은 contracts/CONTRACT_SPEC.md 하나이고, git은 실행하지 않았습니다.

- **S-08 (신규):** `resources`가 빈 배열인 자산은 `asset_tier`가 1이어야 합니다.
- **S-02 (수정):** `lease_status: dissolved_to_chaos`인 자산은 유지세 합계에서 제외합니다.
  - 스키마에서 `action`은 항성계 필드이고 `dissolve`가 말소 값입니다. 자산 쪽 말소 값은 `lease_status: dissolved_to_chaos`입니다. 그래서 제외 대상을 이 두 가지로 적었습니다.
  - 제외 대상은 `lease_status: dissolved_to_chaos` 자산과, `action: dissolve`로 말소된 항성계의 자산입니다.
- **§7 변경 이력:** #15(S-02 수정)와 #16(S-08 신설)을 추가했습니다.
- **validate.py:** 두 규칙을 구현했고 케이스 3개를 추가했습니다. 모두 기대대로 나왔습니다.
  - 말소된 자산을 추가해도 유지세는 35 그대로여서 valid입니다.
  - 빈 `resources`에 `asset_tier: 2`는 rejected입니다.
  - 빈 `resources`에 `asset_tier: 1`은 valid입니다.
  - 스크립트가 직접 검사하는 건 자산의 `dissolved_to_chaos` 제외뿐이고, 말소된 항성계의 `action: dissolve` 제외는 검사하지 않습니다.

최종 출력 줄: `ALL EXPECTATIONS MET`
전문은 /private/tmp/claude-501/s/505723631245/scratchpad/validate_output.txt에 있습니다.
