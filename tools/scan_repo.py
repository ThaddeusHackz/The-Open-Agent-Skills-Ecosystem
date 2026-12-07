#!/usr/bin/env python3
"""Scan the whole corpus and emit docs/REPO-SCAN.json.

This is the reproducible engine behind the numbers in README.md and
docs/AI-ATLAS.md. It reads:

  catalog/index.json      totals + coverage
  catalog/skills-sh.json  every skills.sh skill
  catalog/qoder.json      every Qoder skill
  forensics/stats.json    forensic totals
  skills/**/SKILL.md      the actual files on disk

and produces a single machine-readable metrics file plus a short console
summary. Nothing is hard-coded: re-run it after a harvest and the docs can be
regenerated from the result.

Usage
-----
  python3 tools/scan_repo.py                # scan + write docs/REPO-SCAN.json
  python3 tools/scan_repo.py --no-scan      # catalog-only, skip body scan
  python3 tools/scan_repo.py --json -       # print JSON to stdout
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import re
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --------------------------------------------------------------------------
# Ecosystem term table.
#
# Each entry: (group, label, substring, optional_regex)
# A skill "mentions" the term when the lowercase substring appears (cheap,
# memchr-fast) and the optional regex confirms a word boundary (correct).
# Order matters only for presentation.
# --------------------------------------------------------------------------
TERMS: list[tuple[str, str, str, str | None]] = [
    # ---- agent runtimes / coding agents ----
    ("agent", "Claude Code", "claude code", None),
    ("agent", "Claude Agent SDK", "agent sdk", None),
    ("agent", "OpenAI Codex", "codex", r"\bcodex\b"),
    ("agent", "Cursor", "cursor", r"\bcursor\b"),
    ("agent", "GitHub Copilot", "copilot", None),
    ("agent", "Windsurf", "windsurf", None),
    ("agent", "Gemini CLI", "gemini cli", None),
    ("agent", "Qwen Code", "qwen code", None),
    ("agent", "Qoder", "qoder", r"\bqoder\b"),
    ("agent", "Cline", "cline", r"\bcline\b"),
    ("agent", "Roo Code", "roo code", None),
    ("agent", "Kilo Code", "kilo code", None),
    ("agent", "Aider", "aider", r"\baider\b"),
    ("agent", "Goose", "goose", r"\bgoose\b"),
    ("agent", "OpenCode", "opencode", None),
    ("agent", "Kiro", "kiro", r"\bkiro\b"),
    ("agent", "Trae", "trae", r"\btrae\b"),
    ("agent", "Zed", "zed", r"\bzed\b"),
    ("agent", "Factory Droid", "droid", r"\bdroid\b"),
    ("agent", "Devin", "devin", r"\bdevin\b"),
    ("agent", "Replit Agent", "replit", None),
    ("agent", "Bolt.new", "bolt.new", None),
    ("agent", "Lovable", "lovable", None),
    ("agent", "v0", "v0.dev", None),
    ("agent", "Warp", "warp", r"warp (terminal|dev|agent)\.?|warp\.dev"),
    ("agent", "Tabnine", "tabnine", None),
    ("agent", "Amazon Q", "amazon q", None),
    ("agent", "Augment Code", "augment code", None),
    ("agent", "OpenHands", "openhands", None),
    ("agent", "SWE-agent", "swe-agent", None),
    ("agent", "Antigravity", "antigravity", r"antigravity (ide|editor|agent)|google antigravity"),
    ("agent", "CodeBuddy", "codebuddy", None),
    ("agent", "Zcode", "zcode", None),
    ("agent", "Nous Research", "nous research", None),
    # ---- 2023-2026 agent frameworks ----
    ("framework", "OpenClaw", "openclaw", None),
    ("framework", "Clawdbot", "clawdbot", None),
    ("framework", "Moltbot", "moltbot", None),
    ("framework", "LangChain", "langchain", None),
    ("framework", "LangGraph", "langgraph", None),
    ("framework", "LlamaIndex", "llamaindex", None),
    ("framework", "CrewAI", "crewai", None),
    ("framework", "AutoGen", "autogen", r"\bautogen\b|autogen studio"),
    ("framework", "Semantic Kernel", "semantic kernel", None),
    ("framework", "Pydantic AI", "pydantic ai", None),
    ("framework", "Agno", "agno", r"\bagno\b"),
    ("framework", "Mastra", "mastra", None),
    ("framework", "Letta / MemGPT", "letta", r"\bletta\b|memgpt"),
    ("framework", "AutoGPT", "autogpt", None),
    ("framework", "BabyAGI", "babyagi", None),
    ("framework", "MetaGPT", "metagpt", None),
    ("framework", "Dify", "dify", r"\bdify\b"),
    ("framework", "Flowise", "flowise", None),
    ("framework", "n8n", "n8n", None),
    ("framework", "Zapier", "zapier", None),
    ("framework", "Retool", "retool", r"retool\.com|retool (app|workflow)"),
    ("framework", "Coze", "coze", r"\bcoze\b"),
    ("framework", "Botpress", "botpress", None),
    ("framework", "Voiceflow", "voiceflow", None),
    ("framework", "Copilot Studio", "copilot studio", None),
    ("framework", "Power Automate", "power automate", None),
    ("framework", "Agentforce", "agentforce", None),
    ("framework", "ServiceNow", "servicenow", None),
    # ---- protocols ----
    ("protocol", "MCP", "mcp", r"\bmcp\b|model context protocol"),
    ("protocol", "A2A", "a2a", r"\ba2a\b|agent2agent"),
    ("protocol", "SKILL.md standard", "skill.md", None),
    ("protocol", "AGENTS.md", "agents.md", None),
    ("protocol", "Prompt engineering", "prompt engineering", None),
    ("protocol", "RAG", "rag", r"\brag\b|retrieval[- ]augmented"),
    # ---- models & labs ----
    ("model", "Anthropic", "anthropic", None),
    ("model", "Claude", "claude", r"\bclaude\b"),
    ("model", "OpenAI", "openai", None),
    ("model", "GPT-4", "gpt-4", None),
    ("model", "GPT-5", "gpt-5", None),
    ("model", "Gemini", "gemini", r"\bgemini\b"),
    ("model", "DeepMind", "deepmind", None),
    ("model", "Llama", "llama", r"\bllama\b"),
    ("model", "Mistral", "mistral", None),
    ("model", "Grok", "grok", r"\bgrok\b"),
    ("model", "DeepSeek", "deepseek", None),
    ("model", "Qwen", "qwen", r"\bqwen\b"),
    ("model", "Kimi", "kimi", r"\bkimi\b"),
    ("model", "GLM / Zhipu", "glm", r"\bglm-?[0-9]|glm[- ]?4|zhipu|chatglm"),
    ("model", "MiniMax", "minimax", r"minimax (ai|m2|text|abab|model)"),
    ("model", "Doubao", "doubao", None),
    ("model", "ERNIE / Baidu", "ernie", r"\bernie\b"),
    ("model", "Cohere", "cohere", r"\bcohere\b"),
    ("model", "Perplexity", "perplexity", None),
    ("model", "Ollama", "ollama", None),
    ("model", "LM Studio", "lm studio", None),
    ("model", "vLLM", "vllm", None),
    ("model", "Hugging Face", "hugging face", None),
    ("model", "Replicate", "replicate", r"replicate\.com|replicate ai|replicate api"),
    ("model", "Together AI", "together.ai", None),
    ("model", "Groq", "groq", r"\bgroq\b"),
    ("model", "Fireworks", "fireworks.ai", None),
    ("model", "OpenRouter", "openrouter", None),
    ("model", "Bedrock", "bedrock", None),
    ("model", "Vertex AI", "vertex ai", None),
    ("model", "Azure OpenAI", "azure openai", None),
    ("model", "Databricks", "databricks", None),
    ("model", "SageMaker", "sagemaker", None),
    ("model", "watsonx", "watsonx", None),
    ("model", "NVIDIA", "nvidia", None),
    # ---- cloud, data, SaaS ----
    ("platform", "AWS", "aws", r"\baws\b|amazon web services"),
    ("platform", "Microsoft Azure", "azure", r"\bazure\b"),
    ("platform", "Google Cloud", "google cloud", None),
    ("platform", "Kubernetes", "kubernetes", None),
    ("platform", "Docker", "docker", None),
    ("platform", "Terraform", "terraform", None),
    ("platform", "Vercel", "vercel", None),
    ("platform", "Cloudflare", "cloudflare", None),
    ("platform", "Supabase", "supabase", None),
    ("platform", "Firebase", "firebase", None),
    ("platform", "Neon", "neon", r"neon\.tech|neon (database|postgres|branch|db)"),
    ("platform", "GitHub", "github", None),
    ("platform", "Slack", "slack", r"\bslack\b"),
    ("platform", "Notion", "notion", r"notion\.so|notion (page|database|api|mcp|workspace)"),
    ("platform", "Linear", "linear", r"linear\.app|linear (issue|team|project|ticket|mcp)"),
    ("platform", "Jira", "jira", None),
    ("platform", "Figma", "figma", None),
    ("platform", "Stripe", "stripe", None),
    ("platform", "Shopify", "shopify", None),
    ("platform", "HubSpot", "hubspot", None),
    ("platform", "Salesforce", "salesforce", None),
    ("platform", "Atlassian", "atlassian", None),
    ("platform", "Twilio", "twilio", None),
    ("platform", "Airtable", "airtable", None),
    ("platform", "Google Workspace", "gmail", None),
    ("platform", "Snowflake", "snowflake", None),
    ("platform", "MongoDB", "mongodb", None),
    ("platform", "PostgreSQL", "postgres", None),
    ("platform", "Redis", "redis", r"\bredis\b"),
    ("platform", "Pinecone", "pinecone", None),
    ("platform", "Weaviate", "weaviate", None),
    ("platform", "Qdrant", "qdrant", None),
    ("platform", "Milvus", "milvus", None),
    ("platform", "Chroma", "chroma", r"\bchroma\b"),
    ("platform", "pgvector", "pgvector", None),
    ("platform", "FAISS", "faiss", None),
    # ---- domains ----
    ("domain", "Security / AppSec", "security", r"\bsecurity\b|appsec"),
    ("domain", "Penetration testing", "penetration test", None),
    ("domain", "Testing / QA", "testing", r"\btesting\b|unit test"),
    ("domain", "Design / UI", "design", r"\bdesign\b"),
    ("domain", "Frontend", "frontend", None),
    ("domain", "Backend", "backend", None),
    ("domain", "Mobile / iOS / Android", "mobile", r"\bmobile\b|\bios\b|android"),
    ("domain", "DevOps", "devops", None),
    ("domain", "Observability", "observability", None),
    ("domain", "Data engineering", "data pipeline", None),
    ("domain", "Data analysis", "data analysis", None),
    ("domain", "Marketing", "marketing", None),
    ("domain", "SEO", "seo", r"\bseo\b"),
    ("domain", "Legal", "legal", r"\blegal\b"),
    ("domain", "Finance / Trading", "finance", r"\bfinance\b|trading"),
    ("domain", "Healthcare / Clinical", "healthcare", None),
    ("domain", "Education", "education", None),
    ("domain", "Translation", "translat", None),
    ("domain", "Video", "video", r"\bvideo\b"),
    ("domain", "Image generation", "image generat", None),
    ("domain", "Audio / Speech", "audio", r"\baudio\b|speech"),
    ("domain", "OCR", "ocr", r"\bocr\b"),
    ("domain", "Game development", "game dev", None),
    ("domain", "Accessibility", "accessibility", None),
    ("domain", "Blockchain / Web3", "blockchain", None),
    ("domain", "Robotics", "robotics", None),
    ("domain", "IoT", "iot", r"\biot\b"),
    ("domain", "Fine-tuning", "fine-tun", None),
]


def load(path: str, default):
    p = os.path.join(REPO, path)
    if not os.path.exists(p):
        return default
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def as_int(v) -> int:
    try:
        return int(v or 0)
    except (TypeError, ValueError):
        return 0


def find_skill_files() -> list[str]:
    out = []
    for dp, _dn, fn in os.walk(os.path.join(REPO, "skills")):
        if "SKILL.md" in fn:
            out.append(os.path.join(dp, "SKILL.md"))
    return out


def scan_bodies(files: list[str]) -> tuple[dict[str, int], int]:
    """One pass over every SKILL.md, counting term mentions."""
    # pre-compile confirmation regexes
    compiled = {}
    for group, label, sub, rx in TERMS:
        if rx:
            compiled[label] = (sub, re.compile(rx, re.I))
    counts = collections.Counter()
    scanned = 0
    words = 0
    for p in files:
        try:
            text = open(p, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        scanned += 1
        words += len(text) // 6  # rough
        low = text.lower()
        for group, label, sub, rx in TERMS:
            if sub not in low:
                continue
            if rx:
                s, cre = compiled[label]
                if not cre.search(text):
                    continue
            counts[label] += 1
    return dict(counts), scanned


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-scan", action="store_true",
                    help="skip the SKILL.md body scan (catalog-only)")
    ap.add_argument("--json", metavar="PATH",
                    help="write JSON here ('-' = stdout)")
    args = ap.parse_args()

    t0 = time.time()
    index = load("catalog/index.json", {})
    sscat = load("catalog/skills-sh.json", {}).get("skills", [])
    qdcat = load("catalog/qoder.json", {}).get("skills", [])
    fstats = load("forensics/stats.json", {})

    files = find_skill_files()
    qoder_disk = [p for p in files if os.sep + "qoder" + os.sep in p]
    sssh_disk = [p for p in files if os.sep + "skills-sh" + os.sep in p]

    result: dict = {
        "generated_at": int(time.time()),
        "corpus": {
            "skill_md_on_disk": len(files),
            "skill_md_qoder": len(qoder_disk),
            "skill_md_skills_sh": len(sssh_disk),
            "cataloged_total": (index.get("totals") or {}).get("combined"),
            "cataloged_skills_sh": len(sscat),
            "cataloged_qoder": len(qdcat),
            "supporting_files": len(files) and sum(
                1 for dp, _dn, fn in os.walk(os.path.join(REPO, "skills"))
                for f in fn if f != "SKILL.md"),
            "bytes_total": sum(as_int(s.get("bytes")) for s in sscat)
                          + sum(as_int(s.get("bytes")) for s in qdcat),
            "package_files_qoder": sum(as_int(q.get("files_in_package")) for q in qdcat),
            "installs_skills_sh": sum(as_int(s.get("installs")) for s in sscat),
            "installs_qoder": sum(as_int(q.get("installs")) for q in qdcat),
            "owners_skills_sh": len({s.get("source", "").split("/")[0] for s in sscat}),
            "repos_skills_sh": len({s.get("source") for s in sscat}),
            "authors_qoder": len({q.get("author") or "?" for q in qdcat}),
        },
        "coverage": index.get("coverage", {}),
        "qoder_categories": collections.Counter(
            q.get("category") or "?" for q in qdcat).most_common(),
        "top_owners_skills_sh": collections.Counter(
            s.get("source", "").split("/")[0] for s in sscat).most_common(30),
        "top_repos_skills_sh": collections.Counter(
            s.get("source") for s in sscat).most_common(30),
        "top_authors_qoder": collections.Counter(
            q.get("author") or "(unattributed)" for q in qdcat).most_common(30),
        "official_repos": collections.Counter(
            s.get("source") for s in sscat if s.get("is_official")).most_common(),
        "official_skill_count": sum(1 for s in sscat if s.get("is_official")),
        "top_skills_skills_sh": [
            {"installs": as_int(s.get("installs")), "source": s.get("source"),
             "skill": s.get("skill_id")}
            for s in sorted(sscat, key=lambda x: -as_int(x.get("installs")))[:25]
        ],
        "top_skills_qoder": [
            {"installs": as_int(q.get("installs")), "name": q.get("name"),
             "author": q.get("author"), "category": q.get("category")}
            for q in sorted(qdcat, key=lambda x: -as_int(x.get("installs")))[:25]
        ],
        "forensics": fstats,
    }

    if not args.no_scan:
        counts, scanned = scan_bodies(files)
        result["scan"] = {
            "files_scanned": scanned,
            "mentions": [
                {"group": g, "label": lbl, "skills": counts.get(lbl, 0),
                 "pct": round(100.0 * counts.get(lbl, 0) / max(scanned, 1), 1)}
                for g, lbl, _s, _r in TERMS
            ],
        }
        result["scan"]["mentions"].sort(key=lambda m: -m["skills"])

    out = args.json or os.path.join(REPO, "docs", "REPO-SCAN.json")
    payload = json.dumps(result, indent=2, ensure_ascii=False)
    if out == "-":
        print(payload)
    else:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(payload + "\n")
        c = result["corpus"]
        print(f"wrote {os.path.relpath(out, REPO)}")
        print(f"  SKILL.md on disk : {c['skill_md_on_disk']:,}")
        print(f"  cataloged        : {c['cataloged_total']:,}")
        print(f"  installs         : "
              f"{c['installs_skills_sh'] + c['installs_qoder']:,}")
        if "scan" in result:
            top = result["scan"]["mentions"][:5]
            print("  top mentions     : " +
                  ", ".join(f"{m['label']} {m['pct']}%" for m in top))
        print(f"  elapsed          : {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
