"""Invented deterministic LSP peer for adapter lifecycle and failure tests."""

import json
import sys
import time
from pathlib import Path


def read():
    """Read one synthetic Content-Length frame from stdin."""
    length = None
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            return None
        if line == b"\r\n":
            break
        name, _, value = line.decode("ascii").partition(":")
        if name.lower() == "content-length":
            length = int(value)
    return json.loads(sys.stdin.buffer.read(length)) if length is not None else None


def send(message):
    """Write a complete Unicode-capable frame."""
    body = json.dumps(message, ensure_ascii=False).encode("utf-8")
    sys.stdout.buffer.write(f"Content-Length: {len(body)}\r\n\r\n".encode("ascii") + body)
    sys.stdout.buffer.flush()


def log(record, message):
    if record is not None:
        with record.open("a", encoding="utf-8") as output:
            output.write(json.dumps(message) + "\n")


def initialized(mode, identifier):
    send(
        {
            "jsonrpc": "2.0",
            "id": identifier,
            "result": {
                "capabilities": {
                    "positionEncoding": "utf-8" if mode == "bad-encoding" else "utf-16",
                    "textDocumentSync": {"openClose": True, "change": 1},
                }
            },
        }
    )


def initialize(mode, message):
    if mode == "exit-initialize":
        raise SystemExit(7)
    if mode == "hang-initialize":
        return None
    if mode == "stderr-flood":
        sys.stderr.buffer.write(b"x" * 1024 * 1024)
        sys.stderr.buffer.flush()
    if mode == "early-requests":
        identifier = message["id"]
        send(
            {
                "jsonrpc": "2.0",
                "id": "configuration",
                "method": "workspace/configuration",
                "params": {"items": [{}, {}]},
            }
        )
        return identifier
    initialized(mode, message["id"])
    return None


def handle_early_reply(mode, message, record, initialize_id):
    if "method" in message:
        return False
    match message.get("id"):
        case "configuration":
            log(record, {"reply": "configuration", "result": message.get("result")})
            send(
                {
                    "jsonrpc": "2.0",
                    "id": "apply-edit",
                    "method": "workspace/applyEdit",
                    "params": {"edit": {"changes": {}}},
                }
            )
        case "apply-edit":
            log(record, {"reply": "apply-edit", "result": message.get("result")})
            initialized(mode, initialize_id)
        case _:
            return False
    return True


def respond(mode, method, message):
    if method == "hold" or (method == "shutdown" and mode == "hang-shutdown"):
        return
    if method == "malformed":
        sys.stdout.buffer.write(b"Content-Length: 1\r\n\r\n{")
        sys.stdout.buffer.flush()
        return
    if method is not None and "id" in message:
        send({"jsonrpc": "2.0", "id": message["id"], "result": message.get("params")})


def main():
    """Run explicitly selected synthetic behaviors; never used by product settings."""
    mode = sys.argv[1] if len(sys.argv) > 1 else "normal"
    record = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    initialize_id = None

    while (message := read()) is not None:
        method = message.get("method")
        if method:
            log(record, {"method": method})
        if method == "exit":
            return
        if handle_early_reply(mode, message, record, initialize_id):
            continue
        if method == "initialize":
            initialize_id = initialize(mode, message)
            continue
        respond(mode, method, message)
    if mode == "hang-eof":
        time.sleep(30)  # Deliberately unresponsive child; the owning test must kill/reap it.


if __name__ == "__main__":
    main()
