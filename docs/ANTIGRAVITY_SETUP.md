# Google Antigravity setup (Windows)

1. Install Python 3.11+, Git and Node.js 20+.
2. Clone: `git clone https://github.com/Nikhil5689/bharattrade-ai.git`
3. Open the repository folder in Google Antigravity.
4. In terminal run: `py -3.11 -m venv .venv`, then `.venv\\Scripts\\Activate.ps1`, then `pip install -r requirements.txt`.
5. Copy `.env.example` to `.env`. Leave `TRADING_MODE=PAPER`. Do not add real keys to Git.
6. Run `python scripts/bootstrap_upstream.py` to fetch the original 11-skill source tree and fixtures unchanged under `vendor/day-trader-skill-upstream`.
7. Run `pytest -q`, then `uvicorn backend.app:app --reload`.
8. Open `http://127.0.0.1:8000/docs`. Live trading is not enabled by this starter.

Antigravity should treat `.agents/skills/bharattrade-orchestrator/SKILL.md` as the project-level instructions. Ask it to implement TODOs in order, add tests, and never enable live order endpoints without a separately reviewed release gate.
