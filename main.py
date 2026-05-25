# -*- coding: utf-8 -*-
"""
main.py
-------
Second Brain Deal Flow Analyzer
--------------------------------
Pipeline:
  1. Load meeting notes from meeting_notes.md
  2. Push each startup's notes into agentmemory (TencentDB-Agent-Memory layer)
  3. Retrieve relevant memories via ChromaDB
  4. Feed context to Hermes AIAgent (gemma4:e2b via Ollama)
  5. Write deal_memo_report.md
"""

import os
import re
import sys
from datetime import datetime
import chromadb
# pyrefly: ignore [missing-import]
from agentmemory import create_memory, wipe_all_memories
from run_agent import AIAgent

# ── Config ─────────────────────────────────────────────────────────────────────
NOTES_FILE   = "meeting_notes.md"
OUTPUT_FILE  = "deal_memo_report.md"
MEMORY_CAT   = "deal_flow"
MODEL        = "gemma4:e2b"
OLLAMA_URL   = "http://localhost:11434/v1"
STORAGE_PATH = os.environ.get("STORAGE_PATH", "./memory")

# ── 1. Load Notes ───────────────────────────────────────────────────────────────
raw_notes = open(NOTES_FILE).read()

blocks = re.split(r"(?=## Meeting)", raw_notes.strip())
blocks = [b.strip() for b in blocks if b.strip()]

print(f"[+] Loaded {len(blocks)} meeting notes from {NOTES_FILE}")

# ── 2. Push to Memory (TencentDB-Agent-Memory layer via agentmemory) ──────────
wipe_all_memories()

for i, block in enumerate(blocks):
    label = block.splitlines()[0].replace("## ", "").strip()
    create_memory(MEMORY_CAT, block, metadata={"deal": label, "index": str(i)})
    print(f"  [mem] Pushed: {label}")

# ── 3. Retrieve via ChromaDB directly ──────────────────────────────────────────
chroma  = chromadb.PersistentClient(path=STORAGE_PATH)
col     = chroma.get_or_create_collection(MEMORY_CAT)
results = col.query(
    query_texts=["startup investment deal flow traction valuation risk"],
    n_results=min(10, col.count()),
    include=["documents", "metadatas", "distances"],
)
docs    = results["documents"][0] if results["documents"] else []
context = "\n\n---\n\n".join(docs)

print(f"\n[*] Retrieved {len(docs)} memory chunks. Sending to Hermes agent...\n")

# ── 4. Hermes AIAgent (built-in, no wrapper) ────────────────────────────────────
agent = AIAgent(
    base_url=OLLAMA_URL,
    model=MODEL,
    quiet_mode=True,
)

prompt = f"""You are a senior venture capital partner. Below are structured notes from recent startup intake meetings pulled from our Second Brain memory system.

MEETING NOTES:
{context}

Your task: Write a comprehensive, professional Deal Memo Report in Markdown covering ALL startups above. For each company include:

1. **Company Overview** - what they do and why it matters
2. **Traction & Metrics** - ARR, MoM growth, NPS, paying customers
3. **Valuation & Ask** - deal terms with a brief sanity check
4. **Team Signal** - pedigree and gaps
5. **Key Risks** - top 2-3 risks with mitigants
6. **Competitive Moat** - differentiation and defensibility
7. **Investment Verdict** - Pass / Watch / Proceed, with one-line rationale

End with a **Portfolio Summary Table** comparing all startups on: Stage, ARR, Ask, Valuation, Verdict.

Write in a crisp, VC-grade professional tone. No fluff."""

report = agent.chat(prompt)

# ── 5. Write Report ─────────────────────────────────────────────────────────────
header = (
    f"# Second Brain -- Deal Flow Report\n"
    f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}  \n"
    f"**Model:** {MODEL} via Ollama (Hermes AIAgent)  \n"
    f"**Memory chunks ingested:** {len(docs)}\n\n---\n\n"
)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(header + report)

print(f"[OK] Deal memo written -> {OUTPUT_FILE}")
