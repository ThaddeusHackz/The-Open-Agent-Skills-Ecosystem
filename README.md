<div align="center">

<img src="docs/assets/banner.svg" alt="The Open Agent Skills Ecosystem — 62,104 skills, 75+ agents, 2020 to 2026" width="100%" />

<img src="docs/assets/typing.svg" alt="Every skill. Every agent. One folder." width="760" />

<br/>

**A complete, offline, machine-readable mirror of the entire agent-skills world —
62,104 skills for 75+ AI agents, spanning January 2020 → December 2026.**

<br/>

[![Live directory](https://img.shields.io/badge/LIVE_DIRECTORY-skills.sh-000000?style=for-the-badge&labelColor=0b1018&color=22d3ee)](https://www.skills.sh/)
[![Skills](https://img.shields.io/badge/SKILLS-62%2C104-a855f7?style=for-the-badge&labelColor=0b1018)](docs/REPO-SCAN.json)
[![Agents](https://img.shields.io/badge/AGENTS-75%2B-ec4899?style=for-the-badge&labelColor=0b1018)](#-every-agent-that-can-read-these-skills)
[![Installs](https://img.shields.io/badge/INSTALLS-122.8M-34d399?style=for-the-badge&labelColor=0b1018)](#-the-numbers)
[![Atlas](https://img.shields.io/badge/AI_ATLAS-165_PRODUCTS-fb923c?style=for-the-badge&labelColor=0b1018)](docs/AI-ATLAS.md)
[![License](https://img.shields.io/badge/LICENSE-MIT-64748b?style=for-the-badge&labelColor=0b1018)](LICENSE)

<br/>

**[⚡ Install in one command](#-install-all-62104-skills-in-one-command)** ·
**[🧭 Explore the AI Atlas](docs/AI-ATLAS.md)** ·
**[🛡️ Read the forensic report](forensics/report.md)** ·
**[🗂️ Browse the catalog](#-what-is-actually-inside)**

</div>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## ✨ What this is

This repository is a **frozen, complete, grep-able snapshot of the agent-skills
ecosystem** — every skill published to the two biggest public directories,
downloaded as real `SKILL.md` packages, cataloged, deduplicated, forensically
scanned and made importable into any agent with one command.

Think of it as **the archive of what AI agents learned to do** between
January 2020 and December 2026:

- 🧠 **The knowledge** — 62,104 skills covering research, design, law, finance,
  security, data, marketing, media, engineering and 30+ more domains
- 🔌 **The wiring** — how agents connect to tools through MCP, AGENTS.md and
  the SKILL.md standard
- 🕰️ **The history** — a verified timeline of how we got from prompt tricks
  to a portable, installable skill format
- 🛡️ **The risk** — a full forensic pass over every file, because a skill is
  executable trust

> **One format, zero lock-in.** A skill is a folder with a `SKILL.md` inside.
> No runtime, no server, no SDK. If your agent can read a file, it can read
> these skills.

<br/>

<div align="center">

| <img src="docs/assets/stat-skills.svg" width="220" /> | <img src="docs/assets/stat-ondisk.svg" width="220" /> | <img src="docs/assets/stat-agents.svg" width="220" /> |
|:--:|:--:|:--:|
| <img src="docs/assets/stat-installs.svg" width="220" /> | <img src="docs/assets/stat-authors.svg" width="220" /> | <img src="docs/assets/stat-forensic.svg" width="220" /> |

</div>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## ⚡ Install all 62,104 skills in one command

```bash
git clone https://github.com/ThaddeusHackz/The-Open-Agent-Skills-Ecosystem.git
cd The-Open-Agent-Skills-Ecosystem

# What agents are supported, and where each one reads skills from?
python3 tools/import_skills.py --list-agents
```

<table>
<tr><td width="50%" valign="top">

**🎯 Target one agent**

```bash
# Claude Code, top 500 most-installed skills
python3 tools/import_skills.py \
  --agent claude --source skills-sh --top 500

# Cursor, scoped to this project only
python3 tools/import_skills.py \
  --agent cursor --scope project --all

# Codex + Gemini, one source each
python3 tools/import_skills.py --agent codex  --source qoder --all
python3 tools/import_skills.py --agent gemini --source skills-sh --all
```

</td><td width="50%" valign="top">

**🌍 Target every agent at once**

```bash
# The universal cross-agent directory
python3 tools/import_skills.py --agent universal --all

# …or skip the tooling entirely
mkdir -p ~/.agents/skills
cp -r skills/qoder/* skills/skills-sh/* ~/.agents/skills/
```

**🔎 Find before you install**

```bash
python3 tools/import_skills.py --list --name-sub react --top 20
python3 tools/import_skills.py --list --category design --min-installs 5000
```

</td></tr>
</table>

**Filters:** `--name-sub` · `--min-installs` · `--category` · `--top` ·
`--limit` · `--skill <id>` · `--source skills-sh|qoder` ·
`--scope user|project` · `--dry-run` · `--force`

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 🤖 Every agent that can read these skills

30 `--agent` targets ship in `tools/import_skills.py`, covering 26 distinct
agent products — and the corpus itself is read natively by 75+ harnesses.

| Agent | `--agent` | Agent | `--agent` | Agent | `--agent` |
|---|:--:|---|:--:|---|:--:|
| **Claude Code** | `claude` | **Cursor** | `cursor` | **OpenAI Codex** | `codex` |
| **GitHub Copilot** | `copilot` | **VS Code** | `vscode` | **Windsurf** | `windsurf` |
| **Gemini CLI** | `gemini` | **Qoder** | `qoder` | **Qoder CN** | `qoder-cn` |
| **Cline** | `cline` | **Amp** | `amp` | **Goose** | `goose` |
| **Kilo Code** | `kilo` | **Kiro** | `kiro` | **OpenCode** | `opencode` |
| **Roo Code** | `roo` | **Trae** | `trae` | **Zed** | `zed` |
| **Factory Droid** | `droid` | **OpenClaw** | `openclaw` | **Clawdbot** | `clawdbot` |
| **Antigravity** | `antigravity` | **Nous Research** | `nous-research` | **CodeBuddy** | `codebuddy` |
| **Zcode** | `zcode` | **Universal** | `universal` | **Any `.agents` reader** | `agents` |

<details>
<summary><b>📁 Where each agent looks for skills</b></summary>

| Agent | User-level | Project-level |
|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Cursor | `~/.cursor/skills` | `.cursor/skills` |
| OpenAI Codex | `~/.codex/skills` | `.codex/skills` |
| GitHub Copilot / VS Code | — | `.github/skills` |
| Windsurf | `~/.codeium/windsurf/skills` | `.windsurf/skills` |
| Gemini CLI | `~/.gemini/skills` | `.gemini/skills` |
| Qoder / Qoder CN | `~/.qoder/skills` / `~/.qoder-cn/skills` | `.qoder/skills` / `.qoder-cn/skills` |
| Cline | `~/.cline/skills` | `.cline/skills` |
| Amp | `~/.amp/skills` | `.amp/skills` |
| Goose | `~/.config/goose/skills` | `.goose/skills` |
| Kilo Code | `~/.kilo/skills` | `.kilo/skills` |
| Kiro | `~/.kiro/skills` | `.kiro/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Roo Code | `~/.roo/skills` | `.roo/skills` |
| Trae | `~/.trae/skills` | `.trae/skills` |
| Zed | `~/.config/zed/skills` | `.agents/skills` |
| Factory Droid | `~/.factory/skills` | `.factory/skills` |
| OpenClaw | `~/.openclaw/skills` | `.openclaw/skills` |
| Clawdbot | `~/.clawdbot/skills` | `.clawdbot/skills` |
| Antigravity | `~/.agent/skills` | `.agent/skills` |
| Nous Research | `~/.nous/skills` | `.nous/skills` |
| CodeBuddy | `~/.codebuddy/skills` | `.codebuddy/skills` |
| Zcode | `~/.zcode/skills` | `.zcode/skills` |
| **Universal (any agent)** | `~/.agents/skills` | `.agents/skills` |

</details>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 📈 The numbers

| Metric | Value |
|---|---:|
| `SKILL.md` packages on disk | **63,294** |
| Skills in the catalog | **62,104** |
| — `skills/skills-sh/` | 18,550 |
| — `skills/qoder/` | 43,554 |
| Supporting files (scripts, refs, assets) | **108,494** |
| Total corpus payload | **584.7 MB** |
| Recorded installs | **122,803,625** |
| — skills.sh | 121,795,030 |
| — Qoder | 1,008,595 |
| skills.sh owners / repositories | **1,824 / 2,220** |
| Qoder independent authors | **8,029** |
| Products tracked with ≥1 mention | **165 of 167** |
| Official verified vendor publishers | **92** repos / 907 skills |
| Forensic findings | 4,119 across 3,210 files (**60,095 clean**) |

<sub>Generated by [`tools/scan_repo.py`](tools/scan_repo.py) → [`docs/REPO-SCAN.json`](docs/REPO-SCAN.json). Re-run it any time; nothing above is hand-typed.</sub>

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 🗂️ What is actually inside

```
skills/
  skills-sh/<owner>/<repo>/<skill>/SKILL.md    # 18,550 — the skills.sh directory
  skills-sh/site/<domain>/<skill>/SKILL.md     #   non-GitHub skills.sh sources
  qoder/<skill-id>__<name>/SKILL.md            # 43,554 — the Qoder marketplace
catalog/
  index.json         # totals, coverage, provenance summary
  skills-sh.json     # id, installs, path, sha256 — every skills.sh skill
  qoder.json         # author, category, installs, path — every Qoder skill
forensics/
  report.md          # the full forensic scan report
  findings.jsonl     # one line per finding (severity, rule, file, excerpt)
  stats.json         # machine-readable totals
docs/
  AI-ATLAS.md        # 🧭 every AI product found in the corpus (165 entries)
  REPO-SCAN.json     # 📊 the reproducible scan output behind every number
  assets/            # the SVGs on this page
tools/
  import_skills.py   # 📥 import into 30 agent targets
  scan_repo.py       # 🔬 measure the whole corpus
  render_atlas.py    # 🧭 rebuild the AI atlas
harvest/             # the pipeline that builds all of the above
harvest-logs/        # raw run logs from the last harvest
```

### 📦 Two corpora, one format

| Corpus | Skills | What it is |
|---|---:|---|
| **`skills/skills-sh/`** | 18,550 | Every skill indexed by [skills.sh](https://www.skills.sh/) — Vercel's open agent-skills directory — as full packages grouped `owner/repo/skill` |
| **`skills/qoder/`** | 43,554 | The complete [Qoder](https://qoder.com) skills marketplace — 100% of its indexed catalog |
| **Combined** | **62,104** | Deduplicated, cataloged, forensically scanned, importable |

### 🎨 By domain

The Qoder marketplace publishes an official taxonomy. This is what 43,554 skills
say they are for:

| Category | Skills | Share | Category | Skills | Share |
|---|---:|---|---|---:|---|
| 📋 Productivity | 6,240 | `██████░░░░░░░░░░░░░░` 14.3% | 🔧 Developer Tools | 1,903 | `██░░░░░░░░░░░░░░░░░░` 4.4% |
| ✍️ Content Creation | 4,078 | `████░░░░░░░░░░░░░░░░` 9.4% | 💰 Finance | 1,541 | `█░░░░░░░░░░░░░░░░░░░` 3.5% |
| 📣 Marketing & Sales | 3,773 | `████░░░░░░░░░░░░░░░░` 8.7% | 💻 Coding | 1,247 | `█░░░░░░░░░░░░░░░░░░░` 2.9% |
| 🌱 Agent Evolution | 3,747 | `████░░░░░░░░░░░░░░░░` 8.6% | 🛡️ Security & Testing | 1,124 | `█░░░░░░░░░░░░░░░░░░░` 2.6% |
| 📚 Knowledge | 3,583 | `████░░░░░░░░░░░░░░░░` 8.2% | 🗺️ Product Management | 1,080 | `█░░░░░░░░░░░░░░░░░░░` 2.5% |
| 🎨 Design | 3,507 | `████░░░░░░░░░░░░░░░░` 8.1% | 🛒 E-commerce & Retail | 948 | `░░░░░░░░░░░░░░░░░░░░` 2.2% |
| 💾 Database & Analytics | 3,016 | `███░░░░░░░░░░░░░░░░░` 6.9% | 👥 HR & Recruiting | 787 | `░░░░░░░░░░░░░░░░░░░░` 1.8% |
| ⚖️ Legal | 2,784 | `███░░░░░░░░░░░░░░░░░` 6.4% | ⚙️ DevOps | 692 | `░░░░░░░░░░░░░░░░░░░░` 1.6% |
| 🧩 Other | 3,057 | `███░░░░░░░░░░░░░░░░░` 7.0% | 🔍 Code Review | 225 | `░░░░░░░░░░░░░░░░░░░░` 0.5% |
|  |  |  | 🔄 Workflow | 222 | `░░░░░░░░░░░░░░░░░░░░` 0.5% |

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 🧭 The AI Agent Atlas

<img src="docs/assets/timeline.svg" alt="Timeline: 2020 prompting era, 2022 chat assistants and agent frameworks, 2023 coding agents, 2024 MCP, 2025 SKILL.md standard, 2026 registry era" width="100%" />

We scanned **every one of the 63,294** files to find out which agents,
frameworks, protocols, models and platforms the ecosystem actually talks about.

**→ [Read the full atlas — 165 products ranked](docs/AI-ATLAS.md)**

### 🏅 The short version

<table>
<tr><td width="50%" valign="top">

**🤖 Agents**

| Agent | Skills |
|---|---:|
| Claude Code | 4,118 |
| Cursor | 2,922 |
| OpenAI Codex | 2,562 |
| GitHub Copilot | 1,085 |
| OpenCode | 572 |
| Windsurf | 315 |
| Gemini CLI | 275 |
| Kiro | 105 |
| Cline | 99 |
| Qoder | 90 |

</td><td width="50%" valign="top">

**🔌 Protocols**

| Protocol | Skills |
|---|---:|
| MCP | 7,499 |
| SKILL.md standard | 7,233 |
| AGENTS.md | 1,792 |
| Prompt engineering | 447 |
| A2A | 182 |
| RAG (retrieval) | 1,269 |

</td></tr>
<tr><td valign="top">

**🧠 Models & labs**

| Lab / model | Skills |
|---|---:|
| Claude (models) | 12,816 |
| Anthropic (company) | 2,219 |
| OpenAI | 2,811 |
| Gemini | 2,208 |
| GPT-4 | 1,081 |
| GPT-5 | 418 |
| Qwen | 498 |
| Ollama | 434 |
| DeepSeek | 426 |
| Llama | 370 |
| Grok | 330 |

</td><td valign="top">

**🧩 Frameworks**

| Framework | Skills |
|---|---:|
| OpenClaw | 8,700 |
| Clawdbot | 1,455 |
| LangChain | 486 |
| n8n | 235 |
| LangGraph | 233 |
| Zapier | 147 |
| CrewAI | 134 |
| LlamaIndex | 122 |
| Moltbot | 118 |
| AutoGen | 71 |

</td></tr>
</table>

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 🕰️ How we got here — 2020 → 2026

<details open>
<summary><b>2020 · The prompting era</b></summary>

GPT-3 lands in June and the first wave of agent prototypes begins. There is no
skill format. A "skill" is a prompt template pasted into a chat box or
hard-coded into a script.
</details>

<details>
<summary><b>2021 · Code models arrive</b></summary>

GitHub Copilot opens the era of code-completion agents. Tooling is closed, per
vendor, and non-portable.
</details>

<details>
<summary><b>2022 · Chat assistants + the first agent frameworks</b></summary>

ChatGPT (November 2022) makes assistants mainstream. LangChain and friends
appear to chain reasoning steps — still libraries, still code, still no
packaging standard.
</details>

<details>
<summary><b>2023 · Autonomous agents go mainstream</b></summary>

AutoGPT, BabyAGI, MetaGPT and AutoGen popularise the agent loop. Cursor,
Aider and OpenHands arrive. People start sharing instruction files — but every
tool reads a different one.
</details>

<details>
<summary><b>2024 · One protocol for tools — MCP</b></summary>

**25 November 2024.** Anthropic publishes the Model Context Protocol (spec
`2024-11-05`), giving agents a universal way to reach tools and data. Agent
frameworks consolidate around LangGraph, CrewAI and LlamaIndex.
</details>

<details>
<summary><b>2025 · The SKILL.md standard is born</b></summary>

- **16 Oct 2025** — Anthropic ships Agent Skills across Claude apps, Claude
  Code 2.0.20 and the API.
- **9 Dec 2025** — The **Agentic AI Foundation** (Linux Foundation) is formed
  around Anthropic's MCP, Block's goose and OpenAI's AGENTS.md.
- **18 Dec 2025** — Agent Skills is published as a **vendor-neutral open
  standard** at agentskills.io, with a spec and reference tooling.
</details>

<details>
<summary><b>2026 · The registry era</b></summary>

- **20 Jan 2026** — Vercel launches the `skills` CLI and the
  [skills.sh](https://www.skills.sh/) directory, ranking packages by anonymous
  install telemetry across 75+ agents.
- **Qoder** opens its marketplace, growing past 43,000 indexed skills.
- **22 Oct 2026** — Anthropic donates the Agent Skills standard, name and logo
  to the AAIF.
- **16 Nov 2026** — This mirror completes its harvest: **62,104 skills**.
</details>

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 🛡️ Security: a skill is executable trust

Every skill instructs an agent that can read your files, run your shell and
reach your network. A `SKILL.md` is not a blog post — it is a set of
instructions your agent will **obey**. So this repo scans all of them.

`harvest/forensics.py` runs a full forensic pass over **every** `SKILL.md`:

- **Structural validation** — frontmatter present, name/description set,
  non-empty body, valid UTF-8, truncation detection
- **20+ abuse rules** — remote-payload-into-shell, decode-and-eval, webhook
  exfiltration, secret harvesting + outbound transfer, reverse shells,
  prompt-injection phrasing, concealment language, anti-forensics, zero-width
  characters, opaque base64 blobs, homoglyph names
- **Duplicate clustering** — SHA-256 clusters across both corpora, including
  cross-source duplicates

| Severity | Findings | Files affected | What it usually means |
|---|---:|---:|---|
| 🔴 **critical** | 606 | 596 | `curl \| bash`, decode-and-eval, `rm -rf /` |
| 🟠 **high** | 820 | 725 | secret harvesting, webhook exfil, reverse shells |
| 🟡 **medium** | 899 | 801 | instruction override, concealment, zero-width chars |
| 🔵 **low** | 1,794 | 1,088 | credential identifiers, unsigned installers |
| ✅ **clean** | — | **60,095** | no findings at all |

**Rules are triage signals, not verdicts.** A skill that legitimately documents
`curl | sh` install steps trips the same rule as malware — 562 critical hits
include install docs and security scanners that merely *quote* the pattern.
Read context before condemning.

**→ [Full report](forensics/report.md)** · [raw findings](forensics/findings.jsonl) · [stats](forensics/stats.json)

<details>
<summary><b>🤔 What is this, actually? (straight answers)</b></summary>

**Is this every skill ever written?** No — and nobody can honestly claim that.
It is a complete mirror of the two largest public skill directories as of the
harvest date, plus everything they index. Private skills, skills traded inside
companies, and skills published after 16 Nov 2026 are not here.

**Does "skills from 2020 to 2026" mean every skill was written in 2020?** No.
The `SKILL.md` format itself only exists from October 2025. What spans 2020–2026
is the *discipline*: prompt templates → instruction files → MCP → SKILL.md. The
timeline above documents that arc, and the corpus documents where it landed.

**Is a "mention" an endorsement?** No. `skills mentioning Claude` counts files
where the word appears — integration, tutorial, comparison or warning all count.

**Can I trust the code in here?** Not blindly. These are **third-party skills
mirrored as-is**. Review before you install, especially anything flagged
critical. That is exactly why the forensic pass exists.

</details>

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 👩‍💻 The most-installed skills

<table>
<tr><td width="50%" valign="top">

**skills.sh — all-time**

| Skill | Installs |
|---|---:|
| `mattpocock/skills` → **setup-ts-deep-modules** | 431,132 |
| `prisma/skills` → **prisma-database-setup** | 429,568 |
| `prisma/skills` → **prisma-cli** | 428,451 |
| `juliusbrussee/caveman` → **caveman-help** | 425,209 |
| `prime-skills/runcomfy-agent-skills` → **kling-3-0** | 422,497 |
| `prisma/skills` → **prisma-postgres** | 421,377 |
| `larksuite/cli` → **lark-okr** | 421,301 |
| `uizze.sh` → **ios-design** | 419,462 |
| `pbakaus/impeccable` → **impeccable** | 412,535 |
| `supabase/agent-skills` → **supabase** | 367,519 |

</td><td width="50%" valign="top">

**Qoder marketplace**

| Skill | Installs |
|---|---:|
| **deep-research** by Jose-Luis-Nunez | 37,520 |
| **drafter-diagram** by yofine | 27,093 |
| **analytics-data-analysis** by Mindrally | 23,074 |
| **ui-designer** by daymade | 22,452 |
| **quickbi-smartq-chat** by Alibaba Cloud | 22,213 |
| **frontend-design** by pcaro90 | 22,174 |
| **content-research-writer** by ComposioHQ | 17,066 |
| **market-research-reports** by K-Dense-AI | 15,374 |
| **notion-infographic** by lexburner | 13,761 |
| **excel-analysis** by davila7 | 12,920 |

</td></tr>
</table>

### 🏢 Official vendor publishers

**907 skills** come from **92 verified official repositories** — the companies
shipping skills for their own products:

`github/awesome-copilot` (196) · `googleworkspace/cli` (95) ·
`aws/agent-toolkit-for-aws` (93) · `anthropics/knowledge-work-plugins` (34) ·
`firecrawl/skills` (32) · `expo/skills` (27) · `flutter/agent-plugins` (25) ·
`cloudflare/skills` (22) · `clerk/skills` (21) · `shopify` (21) ·
`anthropics/skills` (18) · `openai/skills` (16) · `firebase/agent-skills` (17) ·
`vercel-labs/agent-skills` (6) · `microsoft/azure-skills` (5) ·
`stripe/ai` (3) · `hashicorp` · `mongodb` · `prisma` · `neon` · `sentry` ·
`elevenlabs` · `figma` · `wordpress` · `remotion-dev` · `clickhouse` · `resend`

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<br/>

## 🔬 Reproduce every number

No metric in this README is hand-written. The scan is re-runnable:

```bash
python3 tools/scan_repo.py     # → docs/REPO-SCAN.json   (~80s, full corpus)
python3 tools/render_atlas.py  # → docs/AI-ATLAS.md
python3 tools/update_docs.py   # → refresh placeholders
```

`scan_repo.py` does one pass over all 63,294 bodies using a two-stage test —
a fast substring probe, then a word-boundary regex — so `modify` never counts
as Dify and `optimize` never counts as Zed.

<br/>

## 🌐 Live website & API

The canonical, always-updated directory is **[skills.sh](https://www.skills.sh/)**.
This repository is its offline mirror (plus the whole Qoder marketplace).

- 🏆 [Leaderboard](https://www.skills.sh/) · 🔥 [Trending](https://www.skills.sh/trending) · ⚡ [Hot](https://www.skills.sh/hot)
- 📥 Install from anywhere: `npx skills add <owner/repo>`
- 📚 [API docs](https://www.skills.sh/docs/api)
- 🗂️ The static front-door in [`site/`](site/) links straight to the live directory

<br/>

## 🔁 Re-running the harvest

The corpus is built by the [`harvest`](.github/workflows/harvest.yml) GitHub
Actions workflow:

```
endpoint self-test → skills.sh sitemap + leaderboard → GitHub tarball extraction
→ Qoder marketplace sweep → forensic scan → catalog → batched commits
```

It is idempotent and resumable through `.harvest_state/`. Push a change
touching `harvest/**` to trigger it, or dispatch it manually.

<br/>

## ⚖️ Provenance & attribution

- Skills are authored by their **original authors and organisations**. This
  repository **mirrors** them for offline study, auditing and bulk import. It
  does not claim ownership of any skill.
- `catalog/*.json` records the source repository or marketplace id, the author,
  install counts and a **content SHA-256** for every skill.
- Individual skills may carry their own licences in accompanying files. Check
  the skill folder and its upstream source before redistribution.
- Harvest date: **16 November 2026**. Catalogue totals: `62,104` cataloged /
  `63,294` on disk.

<br/>

<img src="docs/assets/divider.svg" width="100%" />

<div align="center">

<br/>

**62,104 skills. 75+ agents. One folder.**

*Collected with care between January 2020 and December 2026.*

[![Live](https://img.shields.io/badge/skills.sh-visit_now-22d3ee?style=for-the-badge&labelColor=0b1018)](https://www.skills.sh/)

<sub>MIT licensed · see [LICENSE](LICENSE)</sub>

</div>
