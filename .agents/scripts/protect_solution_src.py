import json
import sys


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return

    args = payload.get("toolCall", {}).get("args", {}) or {}
    path = str(args.get("Path") or args.get("path") or "")
    norm = path.replace("\\", "/").lower()

    blocked_exts = (".md", ".tmp", ".bak", ".log")
    if "/product/ithelpdesksolution/src/" in norm and norm.endswith(blocked_exts):
        print(json.dumps({
            "decision": "deny",
            "reason": (
                "Blocked: Do not create documentation or temporary files "
                "(.md/.tmp/.bak/.log) inside product/ITHelpDeskSolution/src/ "
                "because 'pac solution pack' packages everything in src/."
            ),
        }))
        return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
