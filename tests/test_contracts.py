from __future__ import annotations

import pytest

from tools.contracts import (
    assert_required_paths,
    validate_openapi_contract,
    validate_ws_frame,
)

OPENAPI_PATH = "openapi/core-api.yaml"
WS_SCHEMA_PATH = "ws/schema.json"


@pytest.mark.contracts
def test_openapi_contract_is_valid() -> None:
    spec = validate_openapi_contract(OPENAPI_PATH)
    assert spec["openapi"] == "3.0.3"


@pytest.mark.contracts
def test_openapi_has_required_story_a2_paths() -> None:
    spec = validate_openapi_contract(OPENAPI_PATH)
    assert_required_paths(spec, ["/health", "/version", "/media/presign"])


@pytest.mark.contracts
def test_ws_schema_accepts_auth_ping_echo_and_pong() -> None:
    validate_ws_frame(WS_SCHEMA_PATH, {"type": "auth", "payload": {"token": "stub"}})
    validate_ws_frame(WS_SCHEMA_PATH, {"type": "ping"})
    validate_ws_frame(WS_SCHEMA_PATH, {"type": "pong"})
    validate_ws_frame(WS_SCHEMA_PATH, {"type": "echo", "payload": "hello"})


@pytest.mark.contracts
def test_ws_schema_rejects_unknown_types_and_extra_fields() -> None:
    with pytest.raises(Exception):
        validate_ws_frame(WS_SCHEMA_PATH, {"type": "unknown"})

    with pytest.raises(Exception):
        validate_ws_frame(WS_SCHEMA_PATH, {"type": "ping", "extra": "not-allowed"})
