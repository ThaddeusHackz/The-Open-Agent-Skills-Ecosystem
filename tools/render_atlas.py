#!/usr/bin/env python3
"""Render docs/AI-ATLAS.md from docs/REPO-SCAN.json.

Every number in the atlas comes from a real scan of the 63,294 SKILL.md files
in this repository. Regenerate with:

    python3 tools/scan_repo.py          # produces docs/REPO-SCAN.json
    python3 tools/render_atlas.py       # produces docs/AI-ATLAS.md
"""
from __future__ import annotations

import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAN = os.path.join(REPO, "docs", "REPO-SCAN.json")
OUT = os.path.join(REPO, "docs", "AI-ATLAS.md")

GROUPS = [
    ("agent", "🤖 Agent runtimes &amp; coding agents",
     "Everything an agent can *be* — the harnesses that load SKILL.md folders."),
    ("framework", "🧩 Agent frameworks &amp; automation platforms",
     "Libraries and no-code tools for wiring models into workflows."),
    ("protocol", "🔌 Protocols &amp; standards",
     "The plumbing that lets skills, tools and agents talk to each other."),
    ("model", "🧠 Models, labs &amp; inference",
     "Model families, labs and the infrastructure that serves them."),
    ("platform", "☁️ Cloud, data &amp; SaaS platforms",
     "The systems skills actually touch when they do work."),
    ("domain", "🎯 Work domains",
     "What the skills are *for* — the jobs they perform."),
]

# Agent import targets shipped in tools/import_skills.py, with the directory
# each one reads. Kept in sync by hand because it mirrors that file.
IMPORT_TARGETS = [
    ("Claude Code", "claude, claude-code", "~/.claude/skills", ".claude/skills"),
    ("Cursor", "cursor", "~/.cursor/skills", ".cursor/skills"),
    ("OpenAI Codex", "codex", "~/.codex/skills", ".codex/skills"),
    ("GitHub Copilot", "copilot, github-copilot", "—", ".github/skills"),
    ("VS Code", "vscode", "—", ".github/skills"),
    ("Windsurf", "windsurf", "~/.codeium/windsurf/skills", ".windsurf/skills"),
    ("Gemini CLI", "gemini", "~/.gemini/skills", ".gemini/skills"),
    ("Qoder", "qoder", "~/.qoder/skills", ".qoder/skills"),
    ("Qoder CN", "qoder-cn", "~/.qoder-cn/skills", ".qoder-cn/skills"),
    ("Cline", "cline", "~/.cline/skills", ".cline/skills"),
    ("Amp", "amp", "~/.amp/skills", ".amp/skills"),
    ("Goose", "goose", "~/.config/goose/skills", ".goose/skills"),
    ("Kilo Code", "kilo", "~/.kilo/skills", ".kilo/skills"),
    ("Kiro", "kiro, kiro-cli", "~/.kiro/skills", ".kiro/skills"),
    ("OpenCode", "opencode", "~/.config/opencode/skills", ".opencode/skills"),
    ("Roo Code", "roo", "~/.roo/skills", ".roo/skills"),
    ("Trae", "trae", "~/.trae/skills", ".trae/skills"),
    ("Zed", "zed", "~/.config/zed/skills", ".agents/skills"),
    ("Factory Droid", "droid", "~/.factory/skills", ".factory/skills"),
    ("OpenClaw", "openclaw", "~/.openclaw/skills", ".openclaw/skills"),
    ("Clawdbot", "clawdbot", "~/.clawdbot/skills", ".clawdbot/skills"),
    ("Antigravity", "antigravity", "~/.agent/skills", ".agent/skills"),
    ("Nous Research", "nous-research", "~/.nous/skills", ".nous/skills"),
    ("CodeBuddy", "codebuddy", "~/.codebuddy/skills", ".codebuddy/skills"),
    ("Zcode", "zcode", "~/.zcode/skills", ".zcode/skills"),
    ("Universal (any agent)", "universal, agents", "~/.agents/skills", ".agents/skills"),
]

TIMELINE = [
    ("2020", "Prompting era",
     "GPT-3 lands in June and the first wave of agent prototypes begins. "
     "There is no skill format; a \"skill\" is a prompt template pasted into a "
     "chat box or hard-coded into a script."),
    ("2021", "Copilot &amp; code models",
     "GitHub Copilot opens the era of code-completion agents. Tooling is "
     "closed, per-vendor and non-portable."),
    ("2022", "Chat assistants + first agent frameworks",
     "ChatGPT (Nov 2022) makes assistants mainstream. LangChain and friends "
     "appear to chain reasoning steps — still libraries, still code, no "
     "packaging standard."),
    ("2023", "Autonomous agents go mainstream",
     "AutoGPT, BabyAGI, MetaGPT and AutoGen popularise the \"agent loop\". "
     "Cursor, Aider, OpenHands and Devin-style coding agents arrive. "
     "Prompt/instruction files start to get shared, but every tool reads a "
     "different one."),
    ("2024", "One protocol for tools — MCP",
     "Anthropic publishes the Model Context Protocol on 25 Nov 2024 "
     "(spec <code>2024-11-05</code>), giving agents a universal way to reach "
     "tools and data. Agent frameworks consolidate around LangGraph, CrewAI "
     "and LlamaIndex."),
    ("2025", "The SKILL.md standard is born",
     "16 Oct 2025: Anthropic ships Agent Skills across Claude apps, Claude "
     "Code 2.0.20 and the API. 9 Dec 2025: the Agentic AI Foundation (Linux "
     "Foundation) is formed around MCP, Block's goose and OpenAI's AGENTS.md. "
     "18 Dec 2025: Agent Skills is published as a vendor-neutral open "
     "standard at agentskills.io."),
    ("2026", "The registry era",
     "20 Jan 2026: Vercel launches the <code>skills</code> CLI and the "
     "skills.sh directory, ranking packages by anonymous install telemetry "
     "across 75+ agents. Qoder opens its marketplace. 22 Oct 2026: Anthropic "
     "donates the Agent Skills standard, name and logo to the AAIF. "
     "This repository mirrors the result."),
]

NOTES = """\
## How this atlas was built

Every count on this page is produced by scanning the actual skill bodies in
this repository, not by scraping marketing pages:

```bash
python3 tools/scan_repo.py       # reads all 63,294 SKILL.md files
python3 tools/render_atlas.py    # rewrites this document
```

The scanner runs one pass over the corpus. For each tracked product it uses a
two-stage test — a fast case-insensitive substring probe, then a
word-boundary/context regex — so `modify` does not count as Dify and
`optimize` does not count as Zed.

**A mention is not an endorsement.** `skills mentioning Claude` means the word
appears somewhere in the `SKILL.md` body. A skill can mention a product because
it integrates with it, teaches it, mocks it, or warns about it. The percentages
are relative to 63,294 skills, so they do not sum to 100.
"""


def bar(pct: float, width: int = 22) -> str:
    filled = max(0, min(width, round(pct / 100 * width)))
    return "█" * filled + "░" * (width - filled)


def main() -> None:
    with open(SCAN, encoding="utf-8") as fh:
        d = json.load(fh)

    c = d["corpus"]
    N = d["scan"]["files_scanned"]
    mentions = d["scan"]["mentions"]
    fstats = d.get("forensics", {})
    installs = c["installs_skills_sh"] + c["installs_qoder"]

    L: list[str] = []
    a = L.append

    a('<div align="center">\n')
    a('<img src="assets/banner.svg" alt="The Open Agent Skills Ecosystem" width="100%" />\n')
    a("</div>\n")
    a("# 🧭 The AI Agent Atlas\n")
    a("> Every agent, framework, protocol, model and platform that appears across"
      f" **{N:,} SKILL.md files** — and how often it shows up.\n")
    a("| | |\n|---|---:|\n"
      f"| 📦 Skills scanned | **{N:,}** |\n"
      f"| 🧮 Distinct products tracked | **{len(mentions):,}** |\n"
      f"| 🎯 Products with at least one hit | **{sum(1 for m in mentions if m['skills']):,}** |\n"
      f"| 📥 Recorded installs | **{installs:,}** |\n")
    a("\n---\n")

    a("## 📊 The leaderboard, across all groups\n")
    a("| # | Product / project | Group | Skills | Coverage |\n|---:|---|---|---:|---|")
    for i, m in enumerate(mentions[:40], 1):
        g = {k: t for k, t, _b in GROUPS}
        a(f"| {i} | **{m['label']}** | {g.get(m['group'], m['group'])} | "
          f"{m['skills']:,} | `{bar(m['pct'])}` {m['pct']}% |")
    a("\n---\n")

    for key, title, blurb in GROUPS:
        rows = [m for m in mentions if m["group"] == key]
        rows.sort(key=lambda m: -m["skills"])
        hit = [m for m in rows if m["skills"] > 0]
        a(f"## {title}\n")
        a(f"*{blurb}*\n")
        a(f"**{len(hit)} of {len(rows)}** entries appear in the corpus.\n")
        a("| # | Product / project | Skills mentioning | Coverage |")
        a("|---:|---|---:|---|")
        for i, m in enumerate(rows, 1):
            shown = f"{m['skills']:,}" if m["skills"] else "—"
            b = f"`{bar(m['pct'])}` {m['pct']}%" if m["skills"] else ""
            a(f"| {i} | **{m['label']}** | {shown} | {b} |")
        a("")

    a("---\n")
    a("## 🎛️ Native import targets\n")
    a("`tools/import_skills.py` writes skills into the directory each agent "
      "actually reads. Every target below is supported out of the box.\n")
    a("| Agent | `--agent` name | User-level path | Project-level path |")
    a("|---|---|---|---|")
    for name, slug, user, proj in IMPORT_TARGETS:
        a(f"| **{name}** | `{slug}` | `{user}` | `{proj}` |")
    a("")

    a("---\n")
    a("## 🏆 Official vendor publishers\n")
    off = d.get("official_repos") or []
    a(f"{d.get('official_skill_count', 0):,} skills are published by **{len(off)} "
      "verified official repositories** (the `is_official` flag on skills.sh). "
      "The largest:\n")
    a("| Official repository | Skills |\n|---|---:|")
    for src, n in off[:35]:
        a(f"| [`{src}`](https://github.com/{src}) | {n} |")
    a("")

    a("---\n")
    a("## 🥇 Most-installed skills\n")
    a("### skills.sh (by CLI install telemetry)\n")
    a("| Installs | Repository | Skill |\n|---:|---|---|")
    for s in d["top_skills_skills_sh"][:20]:
        a(f"| {s['installs']:,} | `{s['source']}` | **{s['skill']}** |")
    a("\n### Qoder marketplace\n")
    a("| Installs | Skill | Author | Category |\n|---:|---|---|---|")
    for s in d["top_skills_qoder"][:20]:
        a(f"| {s['installs']:,} | **{s['name']}** | {s['author']} | {s['category']} |")
    a("")

    a("---\n")
    a("## 🗂️ Category distribution\n")
    a("### Qoder marketplace categories (official taxonomy)\n")
    a("| Category | Skills | Share |\n|---|---:|---|")
    cat_total = sum(n for _, n in d["qoder_categories"]) or 1
    for cat, n in d["qoder_categories"]:
        a(f"| **{cat}** | {n:,} | `{bar(100 * n / cat_total)}` {100 * n / cat_total:.1f}% |")
    a("")

    a("---\n")
    a("## 🕰️ How we got here: 2020 → 2026\n")
    for year, title, text in TIMELINE:
        a(f"<details>\n<summary><b>{year} — {title}</b></summary>\n\n{text}\n\n</details>\n")

    a("---\n")
    a("## 🔬 Corpus composition\n")
    a("| Metric | Value |\n|---|---:|")
    a(f"| `SKILL.md` files on disk | **{c['skill_md_on_disk']:,}** |")
    a(f"| — from the Qoder marketplace | {c['skill_md_qoder']:,} |")
    a(f"| — from the skills.sh directory | {c['skill_md_skills_sh']:,} |")
    a(f"| Cataloged skills | {c['cataloged_total']:,} |")
    a(f"| Supporting files (scripts, refs, assets) | {c['supporting_files']:,} |")
    a(f"| Total corpus payload | {c['bytes_total'] / 1e6:.1f} MB |")
    a(f"| skills.sh owners | {c['owners_skills_sh']:,} |")
    a(f"| skills.sh repositories | {c['repos_skills_sh']:,} |")
    a(f"| Qoder independent authors | {c['authors_qoder']:,} |")
    a(f"| Installs (skills.sh) | {c['installs_skills_sh']:,} |")
    a(f"| Installs (Qoder) | {c['installs_qoder']:,} |")
    a("")
    if fstats:
        a("### Forensic pass\n")
        a("| Severity | Findings | Files affected |\n|---|---:|---:|")
        sev = fstats.get("findings_by_severity", {})
        worst = fstats.get("files_by_worst_severity", {})
        for k in ("critical", "high", "medium", "low"):
            a(f"| **{k}** | {sev.get(k, 0):,} | {worst.get(k, 0):,} |")
        a(f"| **total** | **{fstats.get('findings_total', 0):,}** | "
          f"**{sum(worst.values()):,}** |")
        a(f"\n{fstats.get('clean_files', 0):,} files are clean. "
          f"{fstats.get('duplicate_clusters', 0):,} duplicate clusters cover "
          f"{fstats.get('duplicate_files', 0):,} files. "
          "See [../forensics/report.md](../forensics/report.md).\n")

    a("---\n")
    a(NOTES)
    a("\n---\n")
    a("## ⚖️ Provenance\n")
    a("Skills are authored by their original creators. This repository mirrors "
      "them for offline study, auditing and bulk import. `catalog/*.json` "
      "records the source repository or marketplace id, the author, install "
      "counts and a SHA-256 of every skill. Nothing here claims ownership of "
      "anyone else's work.\n")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    print(f"wrote {os.path.relpath(OUT, REPO)} ({len(L)} lines)")


if __name__ == "__main__":
    main()
