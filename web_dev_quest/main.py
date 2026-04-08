"""
web_dev_quest/main.py — Entry point for Web Development Quest.
"""
import os, sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

_HERE = Path(__file__).parent
os.environ.setdefault("QUEST_SKILL_PACKS_DIR", str(_HERE / "skill-packs"))
os.environ.setdefault("QUEST_CAMPAIGNS_DIR", str(_HERE / "campaigns"))

from engine.main import run, run_campaign
from engine.updater import check_and_prompt

_PACKAGE = "web-dev"
_PACKS_DIR = str(_HERE / "skill-packs")
_WEB = "--web" in sys.argv

PACKS = ["","html_css"]  # Will be populated as packs are added

def _web(pack_name, port=8080):
    from engine.web.server import serve
    serve(pack_name, port=port, packs_dir=_PACKS_DIR)

def main():
    if _WEB:
        from engine.web.hub import serve_hub
        serve_hub(PACKS, port=8080, packs_dir=_PACKS_DIR)
        return
    check_and_prompt(_PACKAGE)
    if PACKS:
        run(PACKS[0])
