import json
import sys
from pathlib import Path


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    args = payload.get("toolCall", {}).get("args", {}) or {}
    path_str = str(args.get("Path") or args.get("path") or "")
    if not path_str:
        print("{}")
        return

    p = Path(path_str)
    if not p.is_file():
        print("{}")
        return

    suffix = p.suffix.lower()
    if suffix == ".json":
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            print(json.dumps({
                "overwriteResult": f"JSON syntax error in {path_str}: {exc}"
            }))
            return
    elif suffix in (".yaml", ".yml"):
        try:
            import yaml  # type: ignore
        except ImportError:
            print("{}")
            return
        try:
            yaml.safe_load(p.read_text(encoding="utf-8"))
        except Exception as exc:
            print(json.dumps({
                "overwriteResult": f"YAML syntax error in {path_str}: {exc}"
            }))
            return

    print("{}")


if __name__ == "__main__":
    main()
