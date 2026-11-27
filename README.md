# 🌲 Carbon Bouncer

**Stop boiling datacenter water for prompts a 1-line script or local 1B model can answer.**

Built for **Fly.io Hacksgiving 2026** using **Fly.io Sprites**, **TypeSafe AI (Jev)**, and **Ollama**.

## How It Works
1. **System-1 Complexity Judgment (TypeSafe AI / Jev):** Evaluates every incoming prompt with two calibrated `Noul` questions (`is_deterministic` and `needs_frontier`).
2. **Deterministic Truth Table in Code:**
   - `BOUNCED_PYTHON`: Trivial lookups, math, or formatting are bounced with an ecological roast (saves ~2.89 Wh & 15 mL datacenter cooling water).
   - `ROUTED_OLLAMA`: Everyday writing/coding prompts are executed locally via **Ollama** (`llama3.2:1b` / `qwen2.5-coder:7b`) at `$0` cloud cost.
   - `VIP_CLOUD_GRANTED`: Only genuine high-complexity architecture/reasoning prompts earn a cloud frontier pass.
3. **Live Eco-Savings Ledger:** Tracks total bounced calls, Wh saved, mL cooling water saved, and grams of CO2e avoided in SQLite.

## Run Locally or on a Fly.io Sprite
```bash
pip install -r requirements.txt
# Optional: export TYPESAFE_API_KEY="your-key"
# Optional: export OLLAMA_URL="http://127.0.0.1:11434" OLLAMA_MODEL="llama3.2:1b"
uvicorn app:app --host 0.0.0.0 --port 8080
```
