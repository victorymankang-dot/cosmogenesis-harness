# WU-02S 캐논 감사 (rev-canon + HAWKING/FEYNMAN/SAGAN)

**VERDICT: REVISE** (3 blockers, all small text fixes; no CRITICAL_PHYSICS_BREAK)

`harness.py validate`: PASS (0 errors, 1 warning: extra worktree). Schema/CONTRACT_SPEC: OK (see N6).

## BLOCKERS

**B1. BR-01 brief §10.4 and master_treatment §9.2 disagree on names, beat placement and block capabilities** (handoff review point, `rev-canon`).
- `part1_brief.md` §10.4 uses "블록 A/B" and puts the shadow war at "WU-04~05". Treatment §9.2/§9.3 uses 회랑 블록/연산 블록 and puts the proxy war at 1-4 (WU-07, beat 1 and the 1-4 전사). The §10 intro also says the blocks are "unnamed", while the treatment names them 회랑/연산 (가칭).
- Brief §10.4 says block B has its own launch corridor, "고위도·좁은 방위각", so access is expensive. Treatment §9.2 says the 연산 블록 has "대형 발사 능력이 없어" and must rent the corridor. Same-direction but not identical.
- Brief §10.4 says A's own corridor is polluted only by high-altitude destruction, and that low-altitude debris is a months-long weapon. Treatment §9.2 item 3 says "파편운은 쏜 쪽의 발사 회랑도 막는다" with no altitude qualifier.
- Fix, in `part1_brief.md` §10 intro and §10.4: replace "블록 A/B" with 회랑 블록/연산 블록 (가칭). Re-point "그림자 전쟁 비트 (WU-04~05)" to "WU-04 비트 2 반려 코드, WU-07 비트 1 대리전". Change B's line to "자체 대형 발사 능력 없음(회랑 임대 필요)". Add to §9.2 item 3: "저고도 파편은 수개월 내 소멸하므로 쏜 쪽 회랑 봉쇄는 고고도·장기 파괴일 때만; 대리전은 저고도(일시)로 한정".

**B2. §9.2 item 3 places an LEO debris cloud in "지구-달 공간"** (SAGAN/HAWKING).
- Brief §10.1 says cislunar space (low lunar orbit, L1/L2) holds no persistent self-multiplying debris belt, only transient pass-through hazards. The Kessler cloud in the treatment is LEO.
- Fix: change to "지구 저궤도(및 지구-달 통과 경로)의 일시적 파편 위험". Keep the "지구-달 대리전" label only in the sense of "the conflict spans Earth and Moon". Also change the L2 "암흑의 숲" wording from "파편운이 쏜 쪽도 막는다" to "고고도 파괴는 쏜 쪽 회랑도 수 세기 오염" (brief §10.1 table).

**B3. C6 (§9.5) misstates the vacuum-decay physics** (FEYNMAN).
- "진공 붕괴는 광속 전파·비국소 파국" is wrong. A vacuum-decay bubble is a local nucleation event that expands at about c (causal, not nonlocal). The deterrence argument also does not follow from "비국소".
- Fix: "진공 붕괴는 국소 핵생성 후 ≤c로 퍼지는 파국이므로 선택적 억지(가해자만 처벌) 수단이 될 수 없고, 가해자도 휩쓸린다 `[FACT: 이론]`. 작중 억지는 R 급락→유지비 청구서뿐". This keeps the canon conclusion and the beats (2-2, 2-4) unchanged.

## NON-BLOCKING

- N1 Causality (RULE-CAUSAL-01): OK. The Solar-window rejection is decided locally (§9.2 item 4). Nicole is 4.25 ly away and her 1-1 reason-code table predates departure. The Proxima 42-델타 registry (1-4 beat 3) is a separate window. No conflict.
- N2 Valens "구명정 분리": the plan to move a block to Proxima has no physical means in 2170 except Logos-1 tech. Add a half-line that his demand for the mesh blueprints is exactly the missing means. This makes the beat coherent and sets up 2-2. G1-022 is OK because his arc still ends in 2-4. His part-1 screen time is the same as before.
- N3 Character and faction IDs: CHAR-05 = CIV-HUMAN-UN matches bible §4.2. No new CIV IDs. No real countries, companies or persons as villains in §9 or §10 (the brief names the SWF, IEA and ESA only as sources). Terminology (결어긋남, 니콜) is consistent in the reviewed text.
- N4 §9.1: the large-scale homogeneity cite (Hogg 2005, Scrimgeour 2012) is correct. "프랙털" is framed only as an in-story pattern, so no G1-023/G1-065 conflict. The L0 "1-3의 0.25 하락" matches the 1-3 beat and the satire-line rule. Bouvier & Wadhwa 2010, Zurek 2003 and Almheiri-Dong-Harlow 2015 are correctly attributed.
- N5 §9.4 tier table: the treaty IDs exist in §5.5 and the tier enum matches the schema. The signature-hand count 2→3→5→전부 matches the existing foreshadowing lines. TRT-ARKA-00 as `terrestrial_bloc` is a loose fit ("지구 함대 입장"); say so in S-8 or accept it.
- N6 Schema: `coalition_governance_tier` is an optional string enum inside `civilization_relations.items.properties`, additive, with a CONTRACT_SPEC §7C row #28 that matches the enum. The existing 20 gazettes are unaffected (validate PASS).
- N7 Brief §10.1 altitude-lifetime line: "300 km 이하 수년 내(대개 1년 이내)" is muddled next to S31 ("600 km 이하 수년"). Rewrite as "~300 km 이하 수개월~1년, ~600 km 이하 수년".
- N8 Treatment §9.2 satire: the target is forms and procedure; the proxy war has no casualty figures (G1-063 OK).
- N9 Decisions G1-060..067 match the §9.5 S-1..S-8 defaults. All are pending, and every §9 item is tagged `[제안]`.

## FACT SPOT-CHECK

| # | Claim (brief §10) | Result | Verdict |
| :-: | :--- | :--- | :-: |
| 1 | Equatorial surface speed 465 m/s | 2π·6378.137/86164 = 465.1 m/s | OK (computed) |
| 2 | LEO 1° plane change ≈136 m/s; GEO 28.5°→0° ≈1.51 km/s; 5.2°→0° ≈0.28 km/s | 2v·sin(Δi/2) = 136 m/s; 1.514 km/s; 0.279 km/s | OK (computed) |
| 3 | Gidney 2025: <1M qubits, <1 week; Gidney-Ekerå 2019: 20M, 8 h | arXiv 2505.15917 and the Google blog confirm (same assumptions: 0.1% error, 1 μs cycle) | OK |
| 4 | He-3 in regolith ≈4 ppb mean, max ≈10 ppb (Crawford 2015); Apollo 10084 mean 11.8 ppb (9.22–17.9) | Both confirmed. Note: Crawford also cites remote-sensing estimates above 20 ppb in mare areas, and other papers give 1–30 ppb | OK (add the range caveat) |
| 5 | Dilution fridge ≈10 kW direct, ≈26 kW total (Sycamore SI) | Confirmed. The 26 kW is the whole apparatus worst case (includes chilled water and electronics), not only the refrigerator | OK (the "장치 전체" wording is correct; keep it) |
| 6 | Fengyun-1C: 3,438 detected, 2,867 remaining (2016-10) | Not reproduced. The search found 3,378 cataloged with 3,076 in orbit (early 2013, NASA), and 2,392 cataloged in 2018 (AMOS). 2,867→2,392 in about 2 years looks steep | UNVERIFIED, recheck against CelesTrak or NASA ODQN or mark "미확인" |
| 7 | Kosmos 1408: ~1,500 initial, ~1,790 final cataloged; 300 left in 2023-02; 5 left in 2025-11 | ~1,500 initial and ~1,783–1,802 total are confirmed. 661 remained in 2022-08 (SpaceNews). The 2025-11 figure of 5 is not confirmed, and the Orbital Radar register (2026) says the cloud was "half down" in 2026, which conflicts | PARTIAL. Downgrade the "5개" to 미확인 or re-source |
| 8 | ESA 2025 report: ~40,000 tracked, ~11,000 active; MASTER-8 counts | Not rechecked (A, search summary) | Not checked |
| 9 | IEA: data centres 415 TWh (2024), 91% refining share | Not rechecked | Not checked |
| 10 | Fowler 2012: ~3,600 physical qubits per logical qubit | Not rechecked. The wording "임계값 1/10 오류율" is ambiguous (error rate 0.1% vs the 1% threshold) | Not checked, clarify |
| 11 | L1/L2 ≈ 60,000 km from the Moon; PFS-2 fell after 35 days; frozen inclinations 27/50/76/86° | Standard values, consistent with my knowledge | OK (not searched) |

Search coverage: 5 claims checked with WebSearch (rows 3, 4, 5, 6, 7), 2 computed (rows 1, 2). Rows 8–10 were not independently checked.

## 재감사 (rev2)

**FINAL VERDICT: PASS**

- B1 resolved. Treatment §9.2 now opens with a four-point fixed definition: names, proxy war only at WU-07 beat 1 in 2167~2171, the 연산 블록 has no large launcher, and debris is transient. Brief §10.4 now follows it. "블록 A/B" is gone, WU-04~05 contains no force, and the 연산 블록 is a launch-capability-less renter of the corridor.
- B2 resolved. Debris is now low-LEO and temporary, with an explicit statement that cislunar space has no persistent debris belt. Only high-altitude destruction pollutes the shooter's own corridor, and both blocks refrain from it. This is consistent with brief §10.1.
- B3 resolved. C6 now describes vacuum decay as local nucleation spreading at ≤c, so selective deterrence is impossible and the aggressor is swept up too. The in-story deterrent is only the R drop and the maintenance-fee bill. The remaining "비국소" hit (T6) concerns Noesis and is unrelated.
- N7 (altitude lifetimes) is fixed: about 300 km is months to a year, and about 600 km is years.
- CelesTrak SATCAT figures, which I re-fetched with curl on 2026-12-11:

| Object | Catalogued | On orbit | Brief says | Result |
| :--- | :-: | :-: | :-: | :-: |
| FENGYUN 1C DEB | 3,532 | 2,309 | 3,532 / 2,309 | match |
| COSMOS 1408 DEB | 1,806 | 3 | 1,806 / 3 | match |

  The old unreproducible figures are marked 미확인 and removed. The conflict with the "half down in 2026" register is moot.
- `harness.py index` gives 166 sections and `validate` PASSes (0 errors, 1 extra-worktree warning).
- Remaining non-blocking items (N2, N5, the IEA, ESA and Fowler rechecks) are unchanged from the first audit and do not block.
