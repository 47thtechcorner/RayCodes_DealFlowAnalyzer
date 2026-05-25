<!-- SEO: Gemma4 MTP TencentDB Memory Hermes Agent Deal Flow AI Agent Python Ollama -->
<!-- VIDEO: I Upgraded Gemma4 MTP Brain: TencentDB Memory + Hermes Agent Integration! -->
<!-- URL: https://youtu.be/4R3371lR0uU -->

> 🎬 **Watch the full build:** [I Upgraded Gemma4 MTP Brain: TencentDB Memory + Hermes Agent Integration!](https://youtu.be/4R3371lR0uU)

---

# 🧠 Deal Flow Analyzer for Startups

> **A production-ready AI agent pipeline that ingests startup meeting notes into a persistent memory layer and generates structured VC-grade deal memos - automatically.**

Built with **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** (Nous Research), **Ollama**, **Gemma 4 e2b**, and **agentmemory** as the TencentDB-Agent-Memory-compatible storage layer.

---

## 🚀 What It Does

1. **Ingests** raw meeting notes from `meeting_notes.md`
2. **Pushes** each startup's data into a persistent, searchable memory store
3. **Retrieves** the most relevant memory chunks via semantic search
4. **Sends** context to a Gemma 4 e2b agent for synthesis
5. **Generates** a polished `deal_memo_report.md` - ready to share with LPs

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Agent Framework | `hermes-agent` (Nous Research) |
| Intelligence | `gemma4:e2b` via Ollama *(MTP-updated - runs fast on CPU+GPU)* |
| Memory / Storage | `agentmemory` (TencentDB-Agent-Memory layer) |
| Language | Python 3.11+ |

---

## ⚡ Setup - From Scratch

### Prerequisites

- Python 3.11 or higher
- [Ollama](https://ollama.com) installed and running

### 1. Clone and enter the project

```powershell
git clone https://github.com/47thtechcorner/RayCodes_DealFlowAnalyzer.git
cd RayCodes_DealFlowAnalyzer
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Pull the local model (one-time)

```powershell
ollama pull gemma4:e2b
```

> `gemma4:e2b` is Google's Gemma 4 model updated with **Multi-Token Prediction (MTP)** - it generates multiple tokens per forward pass, making local inference noticeably faster than comparable-size models. No API key required.

---

## ▶️ Run

```powershell
python main.py
```

**Expected output:**

```
[+] Loaded 3 meeting notes from meeting_notes.md
  [mem] Pushed: Meeting 1 - NeuraSync AI (Seed Round)
  [mem] Pushed: Meeting 2 - CarbonLedger (Series A)
  [mem] Pushed: Meeting 3 - FleetMind (Pre-Seed)

[*] Retrieved 3 memory chunks. Sending to agent...

[OK] Deal memo written -> deal_memo_report.md
```

The agent outputs a structured Markdown report at `deal_memo_report.md`.

---

## 📁 File Reference

### `run_agent.py`
`AIAgent` is **Hermes' own built-in class** - no custom wrapper. Hermes installs `run_agent.py` at the top level of site-packages, which is where `from run_agent import AIAgent` resolves. The file in this repo is a comment-only placeholder documenting the usage:

```python
from run_agent import AIAgent  # resolves to hermes-agent's built-in module

agent = AIAgent(
    base_url="http://localhost:11434/v1",  # Ollama OpenAI-compat endpoint
    model="gemma4:e2b",
    quiet_mode=True,
)
response = agent.chat("Analyse this startup pitch...")
print(response)
```

### `main.py`
Orchestrates the full pipeline:
- **Parse** `meeting_notes.md` into per-startup blocks
- **Push** each block to `agentmemory` under the `deal_flow` category (TencentDB-Agent-Memory layer)
- **Retrieve** semantically relevant chunks directly via ChromaDB
- **Prompt** Hermes `AIAgent` connected to `gemma4:e2b` via Ollama
- **Write** the final structured report to `deal_memo_report.md`

---

## 💼 Use Cases

- **VC & Angel Funds** - automate first-pass deal screening across hundreds of inbound pitches
- **Corporate Venture Arms** - maintain a searchable institutional memory of all evaluated startups
- **Accelerator Programs** - generate cohort-wide portfolio summaries in seconds
- **Solo Operators & Syndicates** - keep a structured "second brain" of every founder conversation
- **Due Diligence Teams** - cross-reference notes, flag risks, and surface patterns across deals

---

## 🔭 Future Feature Ideas

- **CRM Sync** - push deal verdicts directly to HubSpot, Affinity, or Notion via API
- **Multi-Modal Ingestion** - parse pitch deck PDFs and audio recordings alongside text notes
- **Automated Scoring** - use a fine-tuned model to assign investment scores (1-10) per dimension
- **Trend Detection** - surface macro patterns across the deal pipeline (e.g., clustering by sector)
- **Founder Follow-Up Generator** - auto-draft personalised rejection/interest emails per verdict

---

## 📄 License

MIT - use freely, improve openly.

---

*Built with ❤️ using [Hermes Agent](https://hermes-agent.org) by Nous Research.*

---

<!-- KEYWORDS: gemma4 mtp local ai agent tencentdb agent memory hermes agent deal flow analyzer startup vc memo python ollama chromadb agentmemory multi-token prediction offline llm pipeline venture capital due diligence -->
