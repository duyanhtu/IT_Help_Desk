import json
import re
import sys


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return

    args = payload.get("toolCall", {}).get("args", {}) or {}
    cmd = str(args.get("CommandLine") or args.get("commandLine") or "")

    if re.search(r"\bpac\s+solution\s+sync\b", cmd, re.IGNORECASE):
        print(json.dumps({
            "decision": "deny",
            "reason": (
                "Blocked: Avoid 'pac solution sync' on Windows due to file-locking issues. "
                "Use the ithd-sync-solution workflow (pac solution export + pac solution unpack) instead."
            ),
        }))
        return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
