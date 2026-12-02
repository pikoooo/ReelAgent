#!/usr/bin/env python3
"""Client helper to drive Meta's Edits app on macOS via its local MCP server."""
import argparse
import json
import sys
from pathlib import Path
import urllib.request
import urllib.error

CONFIG_FILE = Path(__file__).resolve().parents[4] / '.tools' / 'edits_config.json'

def load_config():
    if not CONFIG_FILE.exists():
        raise FileNotFoundError(f"Missing edits configuration: {CONFIG_FILE}")
    return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))

def rpc_call(method, params=None):
    cfg = load_config()
    url = cfg["url"]
    token = cfg["token"]

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params or {}
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            if "error" in res:
                raise RuntimeError(res["error"])
            return res.get("result", {})
    except urllib.error.URLError as e:
        raise ConnectionError(f"Failed to communicate with Edits MCP server: {e}")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("state", help="Get current app screen state")
    sub.add_parser("projects", help="List all projects in Edits")

    q_new = sub.add_parser("new", help="Create a new project")
    q_new.add_argument("--name", help="Optional project name")

    q_add = sub.add_parser("add", help="Add media clip to timeline")
    q_add.add_argument("path", type=str, help="Absolute path to media file")
    q_add.add_argument("--kind", choices=["music", "soundEffect", "voiceover"], help="Audio kind if audio")

    args = p.parse_args()

    if args.cmd == "state":
        res = rpc_call("tools/call", {"name": "appState", "arguments": {}})
        print(json.dumps(res, indent=2))
    elif args.cmd == "projects":
        res = rpc_call("tools/call", {"name": "projects", "arguments": {}})
        print(json.dumps(res, indent=2))
    elif args.cmd == "new":
        res = rpc_call("tools/call", {"name": "newProject", "arguments": {}})
        print("Created new project:")
        print(json.dumps(res, indent=2))
    elif args.cmd == "add":
        fpath = str(Path(args.path).resolve())
        params = {"path": fpath}
        if args.kind:
            params["audioKind"] = args.kind
        res = rpc_call("tools/call", {"name": "addMedia", "arguments": params})
        print(f"Added {fpath} to timeline:")
        print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
