#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""בדיקת גרסאות פלאגאינים מול ענף הבסיס. רצה ב-GitHub על כל PR (.github/workflows/validate.yml).

מ-Claude Code 2.1.340 רוב השינויים בפלאגאין ממרקטפלייס של צד שלישי מגיעים למשתמשים רק עם
העלאת מספר גרסה (או התקנה מחדש), ולכן שינוי בלי העלאת גרסה הוא שינוי שאיש לא יקבל.

נכשלת (קוד יציאה 1) כש:
  א. קבצים בתיקיית פלאגאין השתנו מול ענף הבסיס אבל version ב-plugin.json לא עלה.
     (README.md בשורש הפלאגאין לבדו אינו דורש העלאה, לפי CLAUDE.md סעיף 3; _template-plugin מדולג.)
  ב. version ב-plugin.json שונה מ-version ברשומה ב-marketplace.json (כשהרשומה מציינת אחד).
  ג. ה-frontmatter (הבלוק בין שני שורות ה----) של SKILL.md, פקודה או סוכן גדול מ-64KB.
     מעל 32KB: אזהרה בלבד.
בנוסף: הורדת גרסה נכשלת.

פלאגאין חדש (אין plugin.json בענף הבסיס, כולל שינוי שם תיקייה) מדלג על בדיקה א.
ענף הבסיס: המשתנה VALIDATE_BASE_REF, ברירת מחדל origin/main. בלי git או בלי הענף: בדיקה א מדולגת בהודעה.

שימוש מקומי:  python3 scripts/check-plugin-versions.py
"""
import glob
import json
import os
import re
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMPLATE = "_template-plugin"
FM = re.compile(rb"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
ERR_BYTES, WARN_BYTES = 64 * 1024, 32 * 1024
errors, warnings = [], []


def git(*args):
    r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "git " + " ".join(args))
    return r.stdout


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return None


def parse(v):
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", str(v or "").strip())
    return tuple(int(x) for x in m.groups()) if m else None


def check_frontmatter(pdir):
    files = glob.glob(os.path.join(pdir, "skills", "*", "SKILL.md"))
    files += glob.glob(os.path.join(pdir, "commands", "**", "*.md"), recursive=True)
    files += glob.glob(os.path.join(pdir, "agents", "*.md"))
    for f in sorted(files):
        with open(f, "rb") as fh:
            m = FM.match(fh.read())
        if not m:
            continue
        size, rel = len(m.group(1)), os.path.relpath(f, ROOT)
        if size > ERR_BYTES:
            errors.append((rel, f"ה-frontmatter גדול מ-64KB ({size} בתים): Claude Code לא טוען קובץ כזה"))
        elif size > WARN_BYTES:
            warnings.append((rel, f"ה-frontmatter גדול מ-32KB ({size} בתים)"))


def main():
    mp = load(os.path.join(ROOT, ".claude-plugin", "marketplace.json")) or {}
    mp_versions = {p.get("name"): p.get("version") for p in mp.get("plugins", []) if "version" in p}
    ref = os.environ.get("VALIDATE_BASE_REF", "origin/main")
    base = None
    changed = set()
    try:
        git("rev-parse", "--verify", "--quiet", ref + "^{commit}")
        base = git("merge-base", "HEAD", ref).strip()
        changed = set(git("diff", "--name-only", base).split("\n"))
        changed |= set(git("ls-files", "--others", "--exclude-standard").split("\n"))
        changed.discard("")
    except (OSError, RuntimeError) as e:
        print(f"ℹ בדיקת העלאת הגרסה מול {ref} דולגה: {e or 'אין git'}")

    names = []
    for pdir in sorted(glob.glob(os.path.join(ROOT, "plugins", "*"))):
        name = os.path.basename(pdir)
        if not os.path.isdir(pdir) or name == TEMPLATE:
            continue
        names.append(name)
        pj = f"plugins/{name}/.claude-plugin/plugin.json"
        cur = (load(os.path.join(ROOT, pj)) or {}).get("version")
        if name in mp_versions and mp_versions[name] != cur:
            errors.append((".claude-plugin/marketplace.json",
                           f"{name}: version ב-marketplace.json ({mp_versions[name]}) שונה מזה שב-plugin.json ({cur})"))
        check_frontmatter(pdir)
        if base is None:
            continue
        try:
            old = (json.loads(git("show", f"{base}:{pj}"))).get("version")
        except (RuntimeError, json.JSONDecodeError):
            continue  # פלאגאין חדש בענף הזה
        prefix = f"plugins/{name}/"
        touched = sorted(f for f in changed
                         if f.startswith(prefix) and f != prefix + "README.md")
        if cur == old and touched:
            more = f" ועוד {len(touched) - 3}" if len(touched) > 3 else ""
            errors.append((pj, f"{name}: יש שינויים מול {ref} ({', '.join(touched[:3])}{more}) בלי העלאת version "
                               f"(נשאר {cur}). המשתמשים לא יקבלו שינוי בלי גרסה חדשה"))
        o, c = parse(old), parse(cur)
        if o and c and c < o:
            errors.append((pj, f"{name}: הגרסה ירדה מ-{old} ל-{cur}"))

    for path, msg in warnings:
        print(f"⚠ {path}\n    {msg}")
    if errors:
        print(f"נמצאו {len(errors)} שגיאות:\n")
        for path, msg in errors:
            print(f"✗ {path}\n    {msg}")
        return 1
    print(f"✓ בדיקת גרסאות תקינה: {len(names)} פלאגאינים")
    return 0


if __name__ == "__main__":
    sys.exit(main())
