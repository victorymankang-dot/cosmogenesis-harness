# 서브에이전트 보고 — WU-03 style guide

- 모델: opus
- 첫 스폰: 2026-12-09T16:11:31.350Z
- 보고 수: 4

> 에이전트가 작업을 마칠 때 오케스트레이터에게 보낸 최종 보고 원문입니다. 산출물 본체(원고·공보·리뷰·핸드오프)는 각 폴더에 있습니다.

## 보고 1 (2026-12-09T16:17:52.500Z)

I wrote the style guide at `lore/style_guide.md`. It has about 6,400 words (`wc -w`, markdown and tables included) and 56k characters, which is inside the 4,000–7,000 target. That is the only file I created or edited. I did not touch `contracts/` or `ops/`, and I ran no git commands, although one of my commands did include a `git status` call that was blocked before it ran.

**5-line summary**
1. Voice (§1): one narrator throughout, written as a precise, unemotional "기록관". Third-person limited, one POV per scene, past tense, 해라체 narration, sentence-rhythm limits. Track A and Track B change only in density, and §1.5.3 sets rules for the seams between them. Each track gets a do/don't Korean example paragraph.
2. Terminology (§2): a glossary of about 30 terms. `결어긋남` is mandatory; 디코히런스, 탈결맞음, 데코히어런스, 결맞음 상실 and 결 어긋남 are banned. It also covers: Korean official names for PROTO-GEN-01..VED-07 and the part each first becomes allowed in; which speakers may expose PROTO/SOL/CHAR/GAZ/Tier IDs; and Tier-to-wording rules with no unbounded quantity words. Further sections set number, unit and light-year notation, keep LaTeX out of the prose (footnotes and appendix only), put the bible's spellings ahead of 외래어 표기법, and fix how myth sources are cited.
3. Fact vs SF (§3): a three-layer system. L1 is real science, may be stated directly and may be footnoted. L2 is in-world law, attributed to in-world authority and never footnoted. L3 is a character's own hypothesis. Joining L1 and L2 in one causal sentence is a Blocker. Footnotes are capped (Track A 3, Track B 5) and may only cite research-pack sources rated A or B.
4. Voice sheets (§4): sheets for 서지안, 노에시스, 감사관 42-델타 (never a POV character, bureaucratic 하십시오체 register) and 카엘 (any appearance in parts 1–2 is a Blocker). Each has a speech-level matrix and sample lines. Group voices are covered too, including 아르카 dialogue in `[ ]`. The 〈범은하 인과 등기소 공보〉 has a fixed template: 4 header items, 2–5 clauses, 200–700자, and its text must match `gazette_satire_text`.
5. Manuscript format and checklist (§6–7): file layout is YAML frontmatter, then 4–6 scene beats, then the body between `BODY:START/END` markers, then a `GAZETTE` comment. Frontmatter fields include id, part, module_code, track, pov, characters, target/actual_chars, protocols, systems, `world_delta` (events_file, gazette_notice_id, tier_claims, sigma_d_claims, character_moves), and seam. Length targets are 20,000자 (±15%) per module, 22,000자 for each part's first module, and 25,000자 for WU-23. The rev-style checklist has 40 items in groups A–G, each tagged Blocker or Minor, with explicit PASS/REVISE/ESCALATE rules.

**Questions for the editor at GATE-1** (full table in §8)
- **Q1 – where gazettes go in Track A modules:** writer-sci has no write access to `track_a/`. I proposed that the text of record stays in `events.yaml` and integrator inserts it at merge. This needs to agree with integrator's contract schema.
- **Q2 – whether "결맞음" (coherence) can be used:** the banned-term regex in the WU-01 audit catches `결맞`, which blocks a legitimate physics term. For now prose uses "위상 일관성" instead. The style guide itself lists the banned variants as rules, so rev-canon's regex will need to whitelist `lore/style_guide.md`.
- **Q3 – spelling of Landauer:** the bible has 랜드아우어, BR-01 has 랜다우어, and the standard form is 란다우어. For now the guide follows the bible; changing it means lore-res edits the bible.
- **Q4 – how LaTeX and Unicode symbols render in the EPUB/PDF/Web builds:** to be settled at WU-30.
- **Q5 – length and volume split:** about 410,000자 in total. Should the five parts be one book or separate volumes?
- **Q6 – the in-world base year:** none is set yet, so for now no CE dates appear in the prose.
- **Q7 – present tense for 노에시스 thought blocks:** this is the only standing exception to past tense. Allow it or not?
- **Q8 – whether 42-델타 stays non-POV through part 5:** this may need revisiting at GATE-2.
- **Q9 – 로고스 1호:** the name is fixed, but it is not yet defined in canon.
- **Q10 – `[ ]` for 아르카 dialogue:** square brackets could be mistaken for editorial notes. Keep them or switch to a different typeface?
- **Q11 – footnotes per module or end-of-volume commentary:** decide after BR-06.

One item for integrator: the frontmatter field names in §6.3 (`world_delta.tier_claims`, `sigma_d_claims`, `character_moves`, `new_entities_requested`, `seam`) are my proposal. They should be reconciled with integrator's contract work.

## 보고 2 (2026-12-09T16:37:35.228Z)

Revision 1 of `lore/style_guide.md` is done; every requested item is fixed. I edited only that file, ran no git, and did not touch `contracts/` or `ops/`. I checked by grep that the old values are gone (`{3,8}`, `introduced_part3`, `0001` in the samples, 41일/마흔하루, 사천억, the three old frontmatter names, `pov: [CHAR-01, CHAR-02]`). I did not re-run any reviewer tooling. The file is now about 8,100 words by `wc -w` (markup included), above the 4,000–7,000 target, because the reviewers asked for added rules.

**Fixed (one line each)**
1. System IDs: §2.3 now uses `^[A-Z]{3}-[0-9]{3}$`, adds the planet pattern `^[A-Z]{3}-[0-9]{3}-P[0-9]{2}$` and the reserved IDs `GAL-REG-HUB`/`RIM-UNASSIGNED`, and states the global-ledger numbering (PRX-001 is a skipped number, Alpha Centauri gets `ACN-nnn`, no 4-letter prefixes).
2. Kael: §4.4 now says `status: not_introduced` + `introduced_in_part: 3`, becoming `active` at WU-13. The example frontmatter uses the same values.
3. WU-04 template: `pov: [CHAR-01]`, plus a rule that `pov` must come from the per-track POV table. Track A = {CHAR-01, CHAR-04 from part 3}, Track B = {CHAR-01, CHAR-02}. This is now machine-checked in checklist #2.
4. POV rules added to §1.2:
   - Noesis focal instances count as one character: one instance per scene, switches only at scene breaks.
   - 교차 modules alternate by scene.
   - Montage is pieces of at least 300자 split by scene breaks, POV only from the allowed table.
   - Kael is third person from WU-13; WU-02 had left this to WU-03.
   - 42-델타 scenes are written as observation by another POV character or as inserted documents. Interior narration of 42-델타 is a Blocker.
5. 42-델타 never-POV is now a GATE-1 item (§8 Q4), cross-referenced in §1.2 and §4.3.
6. Track A example split into paragraphs of 4 and 5 sentences. Track B example: dialogue moved to its own paragraphs and narration paragraphs brought to 3 sentences each.
7. 마흔하루: removed. §2.5 now draws the line: Korean-word counts (people, objects, native day counts) only up to 20; any count with a duration or measurement unit is in Arabic numerals.
8. 사천억 changed to 4천억, and a rule against spelling out big numbers in Korean words was added.
9. Arka translation: the rule is now noun-form endings only, at most 3 phrases. Example: [이곳의 기억, 무거움. 무거운 것, 오래 남음.]
10. Track alternation text now matches the board: part 1 A-B-A-B, parts 2–4 B-A-B-A, part 5 A-B-A-A. Same-track seams (07→08, 19→20, 22→23) follow the same seam rules.
11. Protocol table split into two columns: "본문 사용 허용 부" (cumulative) and "공보 `applied_myth_protocol` 허용 부" (the bible's main-appearance parts). Frontmatter `protocols` and checklist #7 follow the prose column; the gazette column goes to rev-canon.
12. Checklist made objective:
   - #4: ±15–20% from target is Minor, over ±20% is Blocker.
   - #25: sentence average is per scene, narration only.
   - #26: only similes are counted, by marker words.
   - #24: a fixed list of emotion-label words now sits in §5.1.
   - Minor items are counted per item, with the number of hits listed in the report; #34 alone is judged by hit count.
   - Subjective items #36/#39 are Minor only and need a quoted sentence as evidence.
   - #9 now uses the §2.3 speaker column exactly.
13. Gazette samples now use `GAZ-P1-M01-0000` (reserved for examples); real gazettes start at 0001, and 0000 in a manuscript fails check #2.
14. 1-1 premise is marked `[GATE-1 결정 필요 Q1]`. Recommended default is WU-02's: already expired, 10-year grace period, set at 서울 국제우주법원 등기 분원. All examples (§1.5.1, §4.3, §4.6, §6.3, §6.4) now follow this default.
15. Frontmatter (§6.3) now uses CONTRACT_SPEC field names:
   - `world_delta.systems_delta[]`, `planets_delta[]` and `character_state_updates[]` carry the contract keys and enum values, with `location_ref` vocabulary.
   - The only extra keys are `ref` and `text`, which writer-sci drops when writing `events.yaml`.
   - `tier_claims`, `sigma_d_claims` and `character_moves` are gone, and `seam.from_prev` is now `null` for the first module.
   - Approval of `new_entities_requested` is recorded in rev-canon's audit report.
16. Other reviewer minors also fixed:
   - Provisional voice sheets for 할버슨 (CHAR-05) and 단층음 (CHAR-06), pending GATE-1.
   - Scene-beat merge notation so WU-02's 6 beats can fit fewer scenes.
   - Montage scene-length exception.
   - Odd image in the example replaced: the narrator was in Seoul looking at Earth "rotating".

**Still open for GATE-1 (§8, renumbered)**
- Q1: 1-1 premise. Recommended: WU-02's "already expired + 10-year grace".
- Q2: no 결맞음; use 위상 일관성 instead.
- Q3: Landauer spelling (랜드아우어 / 랜다우어 / 란다우어).
- Q4: 42-델타 never-POV. This conflicts with WU-02's 3-1, 4-3 and 5-2.
- Q5: length targets (~415,000자) and whether to publish as one book or one volume per part.
- Q6: how LaTeX renders in the build (WU-30).
- Q7: present-tense exception for Noesis thought blocks.
- Q8: in-world base year (WU-02 proposes 2164).
- Q9: approve CHAR-05 and CHAR-06.
- Q10: `[ ]` notation for Arka.
- Q11: footnotes per module vs end-of-volume commentary.
- Q12: Track A gazettes enter through `events.yaml`, inserted by integrator.
- Q13: definition of 로고스 1호.

**For integrator**
- `CONTRACT_SPEC.md` 3.1 still says numbering is per prefix ("접두 안 등기 순서"). It needs the global-ledger wording to match the decision and the guide.
- The `WU-04.events.yaml` example gazette text says "만료 예정". That conflicts with the Q1 default if it is adopted.

## 보고 3 (2026-12-09T16:44:44.437Z)

I've changed the 1-1 default in the style guide to WU-02 rev1: scenes before expiry show the countdown, and the module-end gazette records expiry plus the 10-year grace period. I only edited `lore/style_guide.md` and ran no git.

**Changed spots**
- **§1.5.1 Track A example:** the last sentence is now "만료일까지 남은 날은 41일이었다." I rewrote the note under it to say this is a pre-expiry scene, uses no CE year, and writes "41일" in Arabic numerals per §2.5.
- **§2.5 작중 연도:** the relative-time examples now include "만료 41일 전" alongside "유예 기간 3년째".
- **§4.3 42-델타 sample line:** now a pre-expiry notice: "귀 점유의 약정 기간 45억 년은 지구 표준 41일 후 만료됩니다."
- **§4.6 gazette sample:** clause 1 still says "만료되었음". Clause 2 now says the 10-year grace period began at expiry. The note under the sample explains that gazettes record module-end state, so a gazette saying expiry while the scenes show a 41-day countdown is not a contradiction.
- **§6.3 `setting_note`:** "지구 저궤도 등기 법무국, 만료 41일 전 → 만료일". This matches WU-02 rev1's setting, so the earlier "서울 국제우주법원 등기 분원" is gone.
- **§6.4 beat B1:** "지구 저궤도 등기 법무국, 만료 41일 전".
- **§8 Q1:** rewritten. It is still marked `[GATE-1 결정 필요]`, and the recommended default is now WU-02 rev1 (§4.8 G-6). It states the countdown-in-scene versus expiry-in-gazette rule and notes that the CE values (2164.0 notice / 2164.1 expiry / 2174.1 grace end) go only in `timeline_year_earth`. It also says the `WU-04.events.yaml` example needs no change.
- **§8 "확정 항목":** the note that integrator still had to fix CONTRACT_SPEC §3.1 now says §3.1 is aligned.

**Checks**
- grep finds no `{3,8}`, "이미 만료", "유예 기간 첫날" or "국제우주법원" left in the guide.
- I read CONTRACT_SPEC §3.1. It now has `^[A-Z]{3}-[0-9]{3}$`, global-ledger numbering, PRX-001 as a never-issued number, `ACN-nnn` for Alpha Centauri, and the `KLP-001` restart. That matches guide §2.3, so nothing more is needed there.

## 보고 4 (2026-12-09T16:49:54.693Z)

I made all three cleanups, including the optional pre-writing card, in `lore/style_guide.md` only, with no git.

- **42-델타 POV marked resolved (§1.2 table, §4.3 시점, §8 Q4):**
  - The text now says WU-02 rev1 removed every 42-델타 POV assignment, so the conflict is gone.
  - Never-POV stays as a GATE-1 confirmation item. Its tag changed from `[GATE-1 결정 필요 Q4]` to `[GATE-1 확인 Q4]`.
  - The header note on tags now covers both forms.
  - grep finds no remaining "결정 필요 Q4" and no "충돌한다".
- **WU-04 frontmatter example (§6.3 `world_delta.planets_delta`):** it now matches `contracts/drafts/WU-04.events.yaml`.
  - Added `SOL-001-P30` (Tier 2, `grace_period`, Earth orbit lease) as the first entry.
  - Kept `SOL-001-P31` (Tier 1, `active`, asteroid belt), because the contract file has it too.
  - A comment says the Earth body `P03` has no tier (CONTRACT_SPEC §3.3).
- **§2.3 ID table, planet/asset row:** it now separates `SOL-001-P03` (Earth body, no tier) from `SOL-001-P30` (orbit lease asset). It also says P01–P29 are natural bodies and P30–P99 are registered asset units.
- **§0 rewritten as a 10-line 집필 전 확인 카드:** POV/tense, voice, rhythm limits, the `결어긋남` rule, ID/Tier exposure, the protocol allowed-part columns, number rules, fact/SF layers, honorific grid plus the Kael part 1–2 ban, and file format, length and self-check against §7. Each line points to the section with the full rule.
