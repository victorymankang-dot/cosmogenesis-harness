#!/usr/bin/env python3
"""Cosmogenesis harness fold layer.

One CLI for the mechanical work that agents used to do by reading whole files:

  index         build ops/fold/index.json (section tree + line ranges + token estimates)
  pack WU ROLE  print the minimal context bundle for one work unit and one role
  validate      schema / state / board / terminology checks (drift items 1, 2, 4, 5)
  status ID S   record a unit's status in ops/status/<ID>.yaml (one file per unit, no collisions)
  fold          copy ops/status/* into the board.yaml status cache (lead-orch, on main only)
  sync-skills   generate .agent/skills/*/SKILL.md from .claude/agents/*.md (single source)
  decisions     list GATE decisions from ops/decisions.yaml
  check         fail if any generated artefact is stale (index, skills, board cache)
  measure       token estimate of a full read vs a pack, per role

Run with the project venv:  .venv/bin/python -I tools/harness.py <command>
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = {
    "bible": "lore/lore_bible.md",
    "style": "lore/style_guide.md",
    "treatment": "lore/master_treatment.md",
    "spec": "contracts/CONTRACT_SPEC.md",
    "audience": "lore/audience_profile.md",
    "invariants": ".agent/rules/global_invariants.md",
    "handoff": "_workspace/handoff_latest.md",
}
INDEX = ROOT / "ops/fold/index.json"
PROFILES = ROOT / "ops/fold/profiles.yaml"
DECISIONS = ROOT / "ops/decisions.yaml"
STATUS_DIR = ROOT / "ops/status"
BOARD = ROOT / "ops/board.yaml"
STATE = ROOT / "ops/story_state.json"
SCHEMA = ROOT / "contracts/world_delta.schema.json"

FORBIDDEN = ["디코히런스", "탈결맞음"]
OLD_NAMES = ["서지안"]
# paths that may legitimately quote forbidden words or old names (history and rule lists)
HISTORY = ("reviews/", "lore/briefs/", "_workspace/handoffs/", "_workspace/log/")
RULE_FILES = {"lore/style_guide.md", "_workspace/drift_checklist.md", ".agent/rules/global_invariants.md",
              "tools/harness.py", "CLAUDE.md"}
CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def tok(text):
    """Rough token estimate: ~0.9 per Hangul syllable, ~1 per 3.5 other chars."""
    h = len(re.findall(r"[가-힣]", text))
    return int(h * 0.9 + (len(text) - h) / 3.5)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


# ---------------------------------------------------------------- section index
HEAD = re.compile(r"^(#{1,4})\s+(.*)$")


def section_id(title, parent):
    t = title.strip()
    m = re.match(r"(WU-\d+|BR-\d+)\b", t)
    if m:
        return m.group(1)
    m = re.match(r"(\d+(?:\.\d+)*)\.?\s", t + " ")
    if m:
        return m.group(1)
    m = re.match(r"(\d)부\s", t)
    if m:
        return f"part{m.group(1)}"
    m = re.match(r"([A-Z])\.\s", t)
    if m and parent:
        return f"{parent}.{m.group(1)}"
    return None


def sections(text):
    lines = text.split("\n")
    out, stack, fence = [], [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
        if fence:
            continue
        m = HEAD.match(line)
        if not m:
            continue
        level, title = len(m.group(1)), m.group(2)
        while stack and stack[-1]["level"] >= level:
            stack.pop()
        parent = stack[-1]["id"] if stack else None
        sid = section_id(title, parent) or f"{parent or 'root'}/{len(out)}"
        node = {"id": sid, "level": level, "title": title[:80], "start": i + 1, "parent": parent}
        out.append(node)
        stack.append(node)
    seen = {}
    for n in out:  # make ids unique (later duplicates get a suffix)
        if n["id"] in seen:
            seen[n["id"]] += 1
            n["id"] = f"{n['id']}~{seen[n['id']]}"
        else:
            seen[n["id"]] = 0
    for k, n in enumerate(out):  # subtree end = line before next heading of same or higher level
        end = len(lines)
        for m in out[k + 1:]:
            if m["level"] <= n["level"]:
                end = m["start"] - 1
                break
        n["end"] = end
        n["tokens"] = tok("\n".join(lines[n["start"] - 1:end]))
    return out


def build_index():
    idx = {}
    for key, rel in DOCS.items():
        text = read(rel)
        idx[key] = {"path": rel, "sha": sha(text), "tokens": tok(text),
                    "sections": {n["id"]: {k: n[k] for k in ("title", "start", "end", "tokens")}
                                 for n in sections(text)}}
    return idx


def load_index():
    return json.loads(INDEX.read_text()) if INDEX.exists() else build_index()


def slice_doc(key, sid, idx):
    sec = idx[key]["sections"].get(sid)
    if not sec:
        raise KeyError(f"{key}#{sid} not found")
    lines = read(DOCS[key]).split("\n")
    return "\n".join(lines[sec["start"] - 1:sec["end"]]).rstrip()


# ---------------------------------------------------------------- board / status
def board():
    return yaml.safe_load(BOARD.read_text())


def units(b=None):
    b = b or board()
    return {u["id"]: u for u in b.get("work_units", []) + b.get("research_briefs", [])}


def status_of(uid, b=None):
    f = STATUS_DIR / f"{uid}.yaml"
    if f.exists():
        return yaml.safe_load(f.read_text())
    u = units(b).get(uid, {})
    return {"status": u.get("status", "todo"), "revisions": u.get("revisions", 0)}


def cmd_status(a):
    STATUS_DIR.mkdir(parents=True, exist_ok=True)
    cur = status_of(a.id)
    cur["status"] = a.state
    if a.rev is not None:
        cur["revisions"] = a.rev
    if a.note:
        cur["note"] = a.note
    (STATUS_DIR / f"{a.id}.yaml").write_text(yaml.safe_dump(cur, allow_unicode=True, sort_keys=False))
    print(f"{a.id}: {cur}")


def fold_board(write):
    text = BOARD.read_text()
    changed = []
    for f in sorted(STATUS_DIR.glob("*.yaml")):
        uid, st = f.stem, yaml.safe_load(f.read_text())
        pat = re.compile(r"^(\s*- \{ id: " + re.escape(uid) + r",.*)$", re.M)
        m = pat.search(text)
        if not m:
            continue
        line = m.group(1)
        new = re.sub(r"status: [\w-]+", f"status: {st['status']}", line)
        new = re.sub(r"revisions: \d+", f"revisions: {st.get('revisions', 0)}", new)
        if new != line:
            changed.append(uid)
            text = text.replace(line, new)
    if write and changed:
        BOARD.write_text(text)
    return changed


# ---------------------------------------------------------------- pack
def resolve(sel, wu, unit, idx):
    """'doc#section' with @WU and @PART placeholders."""
    sel = sel.replace("@WU", wu).replace("@PART", str(unit.get("part", "")))
    key, sid = sel.split("#", 1)
    return key, sid


def cmd_pack(a, quiet=False):
    idx = load_index()
    prof = yaml.safe_load(PROFILES.read_text())
    if a.role not in prof["roles"]:
        sys.exit(f"unknown role {a.role}; known: {', '.join(prof['roles'])}")
    b = board()
    us = units(b)
    unit = us.get(a.wu)
    if not unit:
        sys.exit(f"unknown unit {a.wu}")
    role = prof["roles"][a.role]
    parts = [f"# Context pack — {a.wu} / {a.role}",
             "> Generated by `tools/harness.py pack`. Read this instead of the full documents. "
             "If you need a section that is not here, read only that section by line range from `ops/fold/index.json`.\n"]
    # unit card
    deps = sorted({d.split(":")[0] for k in ("dependsOn", "draft_dependsOn", "merge_dependsOn")
                   for d in unit.get(k, []) or [] if d.split(":")[0] != a.wu})
    card = {k: unit[k] for k in ("id", "phase", "part", "title", "owner", "reviewers", "advisory", "sf_themes") if k in unit}
    card["status"] = status_of(a.wu, b)
    card["deps"] = {d: status_of(d, b).get("status") for d in deps}
    parts.append("## Unit\n```yaml\n" + yaml.safe_dump(card, allow_unicode=True, sort_keys=False).strip() + "\n```")
    if role.get("state", True):
        parts.append("## Story state\n```json\n" + STATE.read_text().strip() + "\n```")
    # decisions that bind this unit
    if DECISIONS.exists():
        dec = yaml.safe_load(DECISIONS.read_text())
        rel = [d for d in dec["decisions"] if _applies(d, unit)]
        if rel:
            rows = [f"- `{d['id']}` [{d['status']}] {d['title']}: {d.get('ruling') or d.get('default', '')}" for d in rel]
            parts.append("## Binding decisions (ops/decisions.yaml)\n" + "\n".join(rows))
    included = []
    flat = []
    for s in role["sections"]:
        flat.extend(s if isinstance(s, list) else [s])
    for sel in dict.fromkeys(flat):
        key, sid = resolve(sel, a.wu, unit, idx)
        try:
            body = slice_doc(key, sid, idx)
        except KeyError:
            print(f"[pack] missing section {key}#{sid}", file=sys.stderr)
            continue
        included.append(f"{key}#{sid}")
        parts.append(f"<!-- {DOCS[key]}#{sid} -->\n{body}")
    out = "\n\n".join(parts) + "\n"
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(out)
    if not quiet and not a.out:
        sys.stdout.write(out)
    if not quiet:
        print(f"[pack] {a.wu}/{a.role}: ~{tok(out)} tokens, sections: {', '.join(included)}", file=sys.stderr)
    return out


def _applies(d, unit):
    scope = d.get("applies_to", ["all"])
    if d.get("status") == "superseded":
        return False
    return "all" in scope or unit["id"] in scope or f"part{unit.get('part')}" in scope


# ---------------------------------------------------------------- validate
def cmd_validate(a):
    from jsonschema import Draft202012Validator
    errs, warns = [], []
    schema = json.loads(SCHEMA.read_text())
    Draft202012Validator.check_schema(schema)
    sub = dict(schema["$defs"]["story_state"]); sub["$defs"] = schema["$defs"]
    st = json.loads(STATE.read_text())
    errs += [f"story_state: {e.message}" for e in Draft202012Validator(sub).iter_errors(st)]
    v = Draft202012Validator(schema)
    for f in sorted((ROOT / "contracts").glob("*/*.y*ml")):
        doc = yaml.safe_load(f.read_text())
        errs += [f"{f.relative_to(ROOT)}: {e.message}" for e in v.iter_errors(doc)]
        for s in (doc or {}).get("systems_delta") or []:  # S-10 (G1-038)
            combo = s.get("applied_myth_protocols")
            if combo and s.get("applied_myth_protocol") != combo[0]:
                errs.append(f"{f.relative_to(ROOT)}: S-10 {s.get('system_id')} applied_myth_protocol != applied_myth_protocols[0]")
    b = board()
    roster = {r["name"] if isinstance(r, dict) else r for r in b.get("agent_roster", [])}
    agents = {p.stem for p in (ROOT / ".claude/agents").glob("*.md")}
    if roster and roster != agents:
        errs.append(f"board agent_roster {sorted(roster)} != .claude/agents {sorted(agents)}")
    # drift 1: merged narrative units recorded in story_state, in order
    merged = [u["id"] for u in b["work_units"] if status_of(u["id"], b)["status"] == "merged"
              and 4 <= int(u["id"][3:]) <= 23]
    summ = [s.get("wu_id") for s in st.get("completed_module_summaries", [])]
    if merged != summ:
        errs.append(f"drift1: merged narrative units {merged} != story_state summaries {summ}")
    # drift 5: revision cap
    for uid in units(b):
        s = status_of(uid, b)
        if s.get("revisions", 0) >= 2 and s["status"] not in ("merged", "completed", "escalated"):
            errs.append(f"drift5: {uid} at revisions {s['revisions']} without escalation")
    wt = subprocess.run(["git", "worktree", "list"], cwd=ROOT, capture_output=True, text=True).stdout.strip().splitlines()
    if len(wt) > 1:
        warns.append(f"drift5: {len(wt) - 1} extra worktree(s) open")
    # drift 2: terminology, names, control characters
    files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT,
                           capture_output=True, text=True).stdout.split()
    for rel in files:
        if not rel.endswith((".md", ".yaml", ".yml", ".json")):
            continue
        text = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        if CTRL.search(text):
            errs.append(f"control character in {rel}")
        if rel.startswith(HISTORY) or rel in RULE_FILES:
            continue
        for n, line in enumerate(text.split("\n"), 1):
            if "금지" in line or "오역" in line:
                continue
            for w in FORBIDDEN + OLD_NAMES:
                if w in line:
                    errs.append(f"drift2: '{w}' in {rel}:{n}")
    # generated artefacts
    errs += stale()
    for w in warns:
        print("WARN", w)
    for e in errs:
        print("FAIL", e)
    print(f"validate: {'PASS' if not errs else 'FAIL'} ({len(errs)} errors, {len(warns)} warnings)")
    return 1 if errs else 0


# ---------------------------------------------------------------- skills single source
def skill_from_agent(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)$", text, re.S)
    fm, body = yaml.safe_load(m.group(1)), m.group(2)
    role = re.sub(r"\s+—\s+Cosmogenesis Publishing Harness.*$", "", fm.get("description", ""))
    out = {"name": fm["name"], "role": role, "tier": fm.get("tier")}
    if "parent_reviewers" in fm:
        out["parent_reviewers"] = fm["parent_reviewers"]
    out["recommended_model"] = fm.get("model")
    out["isolation"] = fm.get("isolation")
    out["allowed_write_paths"] = fm.get("allowed_write_paths", [])
    head = "---\n" + yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=1000) + "---\n"
    note = "<!-- GENERATED from .claude/agents/{0}.md by tools/harness.py sync-skills. Edit the agent file, not this one. -->\n".format(fm["name"])
    return head + note + body


def skill_targets():
    for p in sorted((ROOT / ".claude/agents").glob("*.md")):
        yield p, ROOT / ".agent/skills" / p.stem / "SKILL.md"


def cmd_sync(a):
    n = 0
    for src, dst in skill_targets():
        want = skill_from_agent(src.read_text())
        if not dst.exists() or dst.read_text() != want:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(want)
            n += 1
    print(f"sync-skills: {n} file(s) written")


# ---------------------------------------------------------------- decisions
def cmd_decisions(a):
    dec = yaml.safe_load(DECISIONS.read_text())
    rows = [d for d in dec["decisions"] if a.all or d["status"] == "pending"]
    for d in rows:
        alias = f" ({', '.join(d['aliases'])})" if d.get("aliases") else ""
        print(f"{d['id']}{alias} [{d['status']}] {d['area']}: {d['title']} — {d.get('ruling') or d.get('default', '')}")
    print(f"{len(rows)} decision(s)")


# ---------------------------------------------------------------- staleness
def stale():
    errs = []
    if not INDEX.exists():
        return ["ops/fold/index.json missing (run: harness.py index)"]
    idx = json.loads(INDEX.read_text())
    for key, rel in DOCS.items():
        if idx.get(key, {}).get("sha") != sha(read(rel)):
            errs.append(f"index stale for {rel} (run: harness.py index)")
    for src, dst in skill_targets():
        if not dst.exists() or dst.read_text() != skill_from_agent(src.read_text()):
            errs.append(f"{dst.relative_to(ROOT)} out of sync (run: harness.py sync-skills)")
    if STATUS_DIR.exists() and fold_board(write=False):
        errs.append("board.yaml status cache differs from ops/status (run: harness.py fold)")
    return errs


def cmd_check(a):
    errs = stale()
    for e in errs:
        print("STALE", e)
    print("check:", "PASS" if not errs else "FAIL")
    return 1 if errs else 0


def cmd_measure(a):
    prof = yaml.safe_load(PROFILES.read_text())
    boot = sum(tok(read(p)) for p in ("CLAUDE.md", DOCS["handoff"], DOCS["invariants"], "ops/board.yaml", "ops/story_state.json"))
    print(f"bootstrap (CLAUDE.md read order): ~{boot} tokens")
    for role, spec in prof["roles"].items():
        full = boot + sum(tok(read(p)) for p in spec.get("full_read_baseline", []))
        ns = argparse.Namespace(wu=a.wu, role=role, out=None)
        packed = tok(cmd_pack(ns, quiet=True))
        print(f"{role:12s} full ~{full:6d}  pack ~{packed:6d}  saved {100 - 100 * packed // max(full, 1):3d}%")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("index")
    x = s.add_parser("pack"); x.add_argument("wu"); x.add_argument("role"); x.add_argument("--out")
    s.add_parser("validate")
    x = s.add_parser("status"); x.add_argument("id"); x.add_argument("state")
    x.add_argument("--rev", type=int); x.add_argument("--note")
    s.add_parser("fold")
    s.add_parser("sync-skills")
    x = s.add_parser("decisions"); x.add_argument("--all", action="store_true")
    s.add_parser("check")
    x = s.add_parser("measure"); x.add_argument("--wu", default="WU-07")
    a = p.parse_args()
    if a.cmd == "index":
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        INDEX.write_text(json.dumps(build_index(), ensure_ascii=False, indent=1) + "\n")
        print(f"index: {sum(len(v['sections']) for v in json.loads(INDEX.read_text()).values())} sections")
    elif a.cmd == "pack":
        cmd_pack(a)
    elif a.cmd == "validate":
        sys.exit(cmd_validate(a))
    elif a.cmd == "status":
        cmd_status(a)
    elif a.cmd == "fold":
        print("fold: updated", fold_board(write=True) or "nothing")
    elif a.cmd == "sync-skills":
        cmd_sync(a)
    elif a.cmd == "decisions":
        cmd_decisions(a)
    elif a.cmd == "check":
        sys.exit(cmd_check(a))
    elif a.cmd == "measure":
        cmd_measure(a)


if __name__ == "__main__":
    main()
