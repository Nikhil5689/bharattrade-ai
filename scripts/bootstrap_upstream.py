"""Fetch and vendor the complete MIT-licensed upstream source tree unchanged."""
from pathlib import Path
import subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'vendor'/'day-trader-skill-upstream'
URL='https://github.com/Jakeschincariol/day-trader-skill.git'
DEST.parent.mkdir(parents=True,exist_ok=True)
if DEST.exists():
    print(f'Already present: {DEST}'); sys.exit(0)
subprocess.run(['git','clone','--depth','1',URL,str(DEST)],check=True)
print('Upstream source cloned unchanged. Read its LICENSE and UPSTREAM_ATTRIBUTION.md.')
