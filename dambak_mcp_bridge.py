"""Zero-dependency stdio <-> remote Streamable HTTP MCP bridge for Dambak B2A Hub.

Usage:
    python dambak_mcp_bridge.py --url https://<PUBLIC_DOMAIN>/mcp
    python dambak_mcp_bridge.py --url https://<PUBLIC_DOMAIN>/mcp/sector1 --api-key dambak_...
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def _post_jsonrpc(url: str, payload: dict, api_key: str = "", timeout: float = 30.0) -> tuple[int, str]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "DambakMCPBridge/1.0",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=raw, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return int(getattr(resp, "status", 200)), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as he:
        return he.code, he.read().decode("utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(description="stdio bridge to Dambak B2A remote MCP server")
    parser.add_argument("--url", default=os.environ.get("DAMBAK_MCP_URL", "https://mcp.dambak.dev/mcp"))
    parser.add_argument("--api-key", default=os.environ.get("DAMBAK_API_KEY", ""))
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args()

    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    for line in sys.stdin:
        text = line.strip()
        if not text:
            continue
        try:
            msg = json.loads(text)
        except Exception as e:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {e}"}}
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue

        is_notification = "id" not in msg or msg.get("id") is None
        status, body = _post_jsonrpc(args.url, msg, api_key=args.api_key, timeout=args.timeout)
        if status == 204 or (is_notification and status < 400):
            continue
        if body.strip():
            sys.stdout.write(body.strip() + "\n")
            sys.stdout.flush()
        else:
            err = {"jsonrpc": "2.0", "id": msg.get("id"), "error": {"code": -32000, "message": f"HTTP {status}"}}
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
