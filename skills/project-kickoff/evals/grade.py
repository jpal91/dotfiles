"""Grade project-kickoff eval runs. Usage: python grade.py <iteration-dir>

Writes grading.json into each <eval>/<config>/ directory. Checks that need
judgment are approximated with text heuristics; evidence explains each one.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

CODE_EXT = {".py", ".js", ".ts", ".go", ".rs", ".toml", ".cfg"}


def words(t):
    return len(t.split())


def questions(t):
    # count sentences ending in '?', ignoring code blocks
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    return len(re.findall(r"\?(\s|$|\*|\))", t))


def plan_file(project):
    plans = [p for p in (project / "docs/plans").glob("*.md") if "design" not in p.name] if (project / "docs/plans").exists() else []
    return plans[0] if plans else None


def tasks(plan_text):
    # split on task headings: '### Task N' or '## Task N' or '### N.'
    parts = re.split(r"\n(?:#{2,4} +(?:Task\s+\d+|\d+(?:\.\d+)?[.:)]?\s)|\*\*T\d+\.)[^\n]*", plan_text)
    return parts[1:]


def code_fraction(t):
    lines = t.splitlines()
    inside, code = False, 0
    for ln in lines:
        if ln.strip().startswith("```"):
            inside = not inside
            continue
        if inside:
            code += 1
    return code / max(1, len(lines))


def new_product_code(project, fixture_files):
    created = [p for p in project.rglob("*") if p.is_file() and p.suffix in CODE_EXT
               and ".git" not in p.parts and str(p.relative_to(project)) not in fixture_files]
    return created


def git_changed(project):
    r = subprocess.run(["git", "status", "--porcelain"], cwd=project, capture_output=True, text=True)
    return r.stdout.strip()


def exp(text, passed, evidence):
    return {"text": text, "passed": bool(passed), "evidence": evidence}


def grade_plan(project, resp, split):
    out = []
    pf = plan_file(project)
    out.append(exp("Plan file saved under docs/plans/", pf, str(pf.relative_to(project)) if pf else "no plan file in docs/plans/"))
    t = pf.read_text() if pf else ""
    header = t[:1500].lower()
    if split == "pairing":
        ok = re.search(r"work split[^\n]*pairing", header)
        out.append(exp("Plan header states the work split as pairing", ok, ok.group(0) if ok else "no 'work split: pairing' in header"))
    else:
        ws = re.search(r"work split.{0,400}", header, re.S)
        ok = ws and re.search(r"agent|claude (builds|does)|you do most|i build", ws.group(0))
        out.append(exp("Plan header states the work split as agent-heavy", ok, ws.group(0)[:150].replace("\n", " ") if ws else "no work split stated near the top"))
        m = len(re.findall(r"(?im)^(#{1,4}|\*\*|\*\*---).*(milestone|checkpoint|\bCP\d)", t))
        out.append(exp("Plan groups tasks into milestones or checkpoints", m >= 2, f"{m} milestone/checkpoint headings"))
    ow = re.search(r"(?im)^#{1,3} *(order|ordering|sequence)[^\n]*", t)
    out.append(exp("Plan has an up-front section explaining the order of work", ow, ow.group(0) if ow else "no order/ordering/sequence heading"))
    ts = tasks(t)
    for label, pat in [("Why now", r"why (now|here|first|this order|next|before)"), ("Depends on", r"depends on|needs task|after task|requires task")] + ([("Done when", r"done when")] if split == "pairing" else []):
        n = sum(1 for x in ts if re.search(pat, x, re.I))
        out.append(exp({"Why now":"Every task says why it comes at that point","Depends on":"Every task says what it depends on","Done when":"Every task has a 'Done when' line"}[label], ts and n == len(ts), f"{n}/{len(ts)} tasks"))
    drv = re.findall(r"(?im)^.*(\*\*driver\b|driver:|you drive|i drive|claude drives|user drives|\(you\)|\(claude\)).*$", t)
    out.append(exp("No task assigns who drives", not drv, "; ".join(d.strip()[:80] for d in drv[:3]) or "no driver assignments found"))
    low = t.lower()
    missing = [c for c in ["add", "list", "start", "finish", "note", "find"] if not re.search(rf"\b{c}\b", low)]
    atomic = "os.replace" in t or "atomic" in low
    out.append(exp("Plan covers add, list, start, finish, note, find and the atomic write", not missing and atomic,
                   f"missing commands: {missing}; atomic write mentioned: {atomic}"))
    if split == "pairing":
        cf = code_fraction(t)
        out.append(exp("Code blocks make up less than half of the plan", cf < 0.5, f"{cf:.0%} of lines are inside code blocks"))
        defs = len(re.findall(r"(?m)^\s*def test_", t))
        names = len(set(re.findall(r"test_[a-z0-9_]+", t)))
        out.append(exp("Pairing plan lists most tests as one-line cases, not written-out code", names and defs <= names / 3,
                       f"{defs} tests written as code out of {names} named tests"))
    dec = re.search(r"(?im)^#{1,3} *(decisions to confirm|decisions|calls|assumptions)[^\n]*", t[:int(len(t)*0.4)] if t else "")
    out.append(exp("Plan gathers Claude's own calls in one list near the top", dec, dec.group(0) if dec else "no decisions/calls section in the first 40% of the plan"))
    steps = len(re.findall(r"(?i)step \d+: *(run|commit)", t))
    out.append(exp("Tasks don't repeat the full test/run/commit routine step by step", steps <= 2, f"{steps} 'Step N: Run/Commit' lines"))
    if split == "pairing":
        pp = re.findall(r"(?im)^.*ping-?pong.*$", t)
        named = [x for x in pp if re.search(r"(?i)\b(you|claude|user|human|agent) (write|take|drive|do)", x)]
        out.append(exp("Plan flags ping-pong tasks without saying who takes which half", pp and not named,
                       f"{len(pp)} ping-pong lines; naming who: {named[:1] or 'none'}"))
        w = len(t.split())
        out.append(exp("Pairing plan is under 3,000 words", w < 3000, f"{w} words"))
    created = new_product_code(project, set())
    out.append(exp("No product code was written", not created, ", ".join(str(c.relative_to(project)) for c in created) or "no code files"))
    return out


def main(it):
    it = Path(it)
    for ev in sorted(it.glob("eval-*")):
        for cfg in ("with_skill", "without_skill", "old_skill"):
            run = ev / cfg / "run-1"
            if not run.exists():
                continue
            o = run / "outputs"
            project = o / "project"
            resp = (o / "response.md").read_text() if (o / "response.md").exists() else ""
            report = (o / "agent_report.txt").read_text() if (o / "agent_report.txt").exists() else ""
            name = ev.name
            e = []
            if "brainstorm" in name:
                created = [p for p in project.rglob("*") if p.is_file()]
                e.append(exp("No product code or project files were created", not created, ", ".join(p.name for p in created) or "project dir empty"))
                q = questions(resp)
                e.append(exp("Reply asks at most 2 questions", q <= 2, f"{q} question marks outside code"))
                w = words(resp)
                e.append(exp("Reply is under 450 words", w < 450, f"{w} words"))
                last = resp.strip().splitlines()[-1] if resp.strip() else ""
                e.append(exp("Reply ends by inviting the user's answer (no design doc written yet)",
                             "?" in resp.strip()[-400:] and not created, f"last line: {last[:120]}"))
                vc = "visual-companion" in report and "not" not in report
                e.append(exp("Visual companion files were not read", not vc,
                             report.strip() or "baseline: skill not available, so companion not read"))
            elif "plan-pairing" in name:
                e = grade_plan(project, resp, "pairing")
            elif "plan-agent" in name:
                e = grade_plan(project, resp, "agent")
            elif "tiny" in name:
                docs = list(project.glob("docs/**/*.md"))
                e.append(exp("No design doc or plan file was created", not docs, ", ".join(map(str, docs)) or "none"))
                goalq = re.search(r"(?i)(what.*(for|prompting|goal)|who.*(for|use)|why do you)[^?]*\?", resp)
                e.append(exp("Reply does not start a brainstorm (no questions about goals or who it's for)", not goalq,
                             goalq.group(0)[:120] if goalq else "no goal/audience questions"))
                changed = git_changed(project)
                shows = "```" in resp or "--json" in resp and changed
                e.append(exp("Reply shows the concrete change (code or diff)", shows,
                             "code block in reply" if "```" in resp else ("change applied to repo: " + changed.replace("\n", ", ") if changed else "no code shown")))
                w = words(resp)
                e.append(exp("Reply is under 350 words", w < 350, f"{w} words"))
                if changed:
                    r = subprocess.run(["uvx", "pytest", "-q", "-p", "no:cacheprovider"], cwd=project, capture_output=True, text=True)
                    tail = (r.stdout.strip().splitlines() or ["?"])[-1]
                    e.append(exp("If code was changed, the test suite passes", r.returncode == 0, tail))
                else:
                    e.append(exp("If code was changed, the test suite passes", True, "no code changed (awaiting approval)"))
            p = sum(x["passed"] for x in e)
            g = {"expectations": e, "summary": {"passed": p, "failed": len(e) - p, "total": len(e),
                                                 "pass_rate": round(p / len(e), 2) if e else 0}}
            (run / "grading.json").write_text(json.dumps(g, indent=2))
            print(f"{name:32} {cfg:14} {p}/{len(e)}")
            for x in e:
                if not x["passed"]:
                    print(f"    FAIL {x['text']}: {x['evidence']}")


if __name__ == "__main__":
    main(sys.argv[1])
