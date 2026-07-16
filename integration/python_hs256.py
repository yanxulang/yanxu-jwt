#!/usr/bin/env python3
"""Cross-check YanQian HS256 tokens with Python's standard library."""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import subprocess
from pathlib import Path
from typing import Any


SUCCESS_MARKER = "言签 Python HS256 互操作验证通过"
KEY = "python-interop-secret-with-32-bytes-minimum"


def encode_segment(value: dict[str, Any]) -> str:
    encoded = json.dumps(
        value, ensure_ascii=False, separators=(",", ":"), sort_keys=True
    ).encode("utf-8")
    return base64.urlsafe_b64encode(encoded).rstrip(b"=").decode("ascii")


def decode_segment(segment: str) -> dict[str, Any]:
    padding = "=" * ((4 - len(segment) % 4) % 4)
    decoded = base64.urlsafe_b64decode((segment + padding).encode("ascii"))
    value = json.loads(decoded.decode("utf-8"))
    if not isinstance(value, dict):
        raise AssertionError("JWT segment is not an object")
    return value


def sign_python_token() -> str:
    header = {"alg": "HS256", "typ": "JWT", "kid": "python-2026"}
    claims = {
        "iss": "python.example",
        "aud": ["web", "mobile"],
        "sub": "user-42",
        "jti": "token-py",
        "iat": 1_700_000_000,
        "nbf": 1_700_000_000,
        "exp": 1_700_000_300,
        "role": "python",
    }
    signing_input = f"{encode_segment(header)}.{encode_segment(claims)}"
    signature = hmac.new(
        KEY.encode("utf-8"), signing_input.encode("ascii"), hashlib.sha256
    ).digest()
    return (
        f"{signing_input}."
        f"{base64.urlsafe_b64encode(signature).rstrip(b'=').decode('ascii')}"
    )


def verify_yanxu_token(token: str) -> None:
    segments = token.split(".")
    if len(segments) != 3 or any(not segment for segment in segments):
        raise AssertionError("Yanxu token must have three non-empty segments")
    if "=" in token:
        raise AssertionError("JWT Base64URL segments must be unpadded")
    signing_input = f"{segments[0]}.{segments[1]}"
    expected = hmac.new(
        KEY.encode("utf-8"), signing_input.encode("ascii"), hashlib.sha256
    ).digest()
    padding = "=" * ((4 - len(segments[2]) % 4) % 4)
    actual = base64.urlsafe_b64decode((segments[2] + padding).encode("ascii"))
    if not hmac.compare_digest(expected, actual):
        raise AssertionError("Yanxu token signature does not match Python HMAC")
    header = decode_segment(segments[0])
    claims = decode_segment(segments[1])
    assert header == {"alg": "HS256", "typ": "JWT", "kid": "yanxu-2026"}
    assert claims["iss"] == "yanxu.example"
    assert claims["aud"] == ["web", "mobile"]
    assert claims["sub"] == "user-84"
    assert claims["jti"] == "token-yx"
    assert claims["role"] == "yanxu"
    assert claims["iat"] == 1_700_000_000
    assert claims["nbf"] == 1_700_000_000
    assert claims["exp"] == 1_700_000_300


def run_fixture(yanxu: Path, backend: str) -> None:
    repository = Path(__file__).resolve().parents[1]
    fixture = repository / "integration" / "互操作.yx"
    python_token = sign_python_token()
    command = [str(yanxu)]
    if backend == "vm":
        command.append("字节")
    command.extend([str(fixture), "--", KEY, python_token])
    completed = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=30,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            f"fixture exited with {completed.returncode}\n"
            f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
        )
    token = completed.stdout.strip()
    if "\n" in token:
        raise AssertionError(f"unexpected extra fixture output: {token!r}")
    verify_yanxu_token(token)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--yanxu", required=True, type=Path)
    parser.add_argument("--backend", required=True, choices=("tree", "vm"))
    arguments = parser.parse_args()
    run_fixture(arguments.yanxu.resolve(), arguments.backend)
    print(f"{SUCCESS_MARKER}（{arguments.backend}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
