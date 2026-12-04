import json
import sys
import time
from datetime import datetime
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parents[5]
SRC_DIR = WORKSPACE_ROOT / "product" / "ITHelpDeskSolution" / "src"
PRODUCT_DIR = WORKSPACE_ROOT / "product" / "ITHelpDeskSolution"
LOG_DIR = Path.home() / ".gemini" / "antigravity" / "sidecar_data" / "solution_watcher"
LOG_FILE = LOG_DIR / "watcher.log"

BLOCKED_EXTS = {".md", ".tmp", ".bak", ".log"}
POLL_INTERVAL_SECONDS = 10


def log(msg: str) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"[{ts}] {msg}\n")


def scan_once(seen_mtimes: dict[str, float]) -> None:
    if SRC_DIR.is_dir():
        for p in SRC_DIR.rglob("*"):
            if p.is_file() and p.suffix.lower() in BLOCKED_EXTS:
                key = f"blocked:{p}"
                mtime = p.stat().st_mtime
                if seen_mtimes.get(key) != mtime:
                    seen_mtimes[key] = mtime
                    log(f"WARN: Forbidden file inside src/: {p.relative_to(WORKSPACE_ROOT)}")

    if PRODUCT_DIR.is_dir():
        for p in PRODUCT_DIR.rglob("*.json"):
            if not p.is_file():
                continue
            key = f"json:{p}"
            mtime = p.stat().st_mtime
            if seen_mtimes.get(key) != mtime:
                seen_mtimes[key] = mtime
                try:
                    json.loads(p.read_text(encoding="utf-8"))
                except Exception as exc:
                    log(f"ERROR: Invalid JSON in {p.relative_to(WORKSPACE_ROOT)}: {exc}")


def main() -> None:
    once = "--once" in sys.argv
    seen_mtimes: dict[str, float] = {}
    log(f"Started IT Help Desk Solution Watcher (root={WORKSPACE_ROOT})")
    if once:
        scan_once(seen_mtimes)
        log("Completed single scan (--once).")
        return

    while True:
        try:
            scan_once(seen_mtimes)
        except Exception as exc:
            log(f"ERROR: Watcher loop exception: {exc}")
        time.sleep(POLL_INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
