import asyncio
import sys
import types
from pathlib import Path

import pytest

SERVER_DIR = Path(__file__).resolve().parents[1] / "template" / "server"
sys.path.insert(0, str(SERVER_DIR))


class FakeWebSocket:
    instances = []

    def __init__(self, context_id, session_id, language, cwd):
        self.context_id = context_id
        self.session_id = session_id
        self.language = language
        self.cwd = cwd
        self.closed = False
        FakeWebSocket.instances.append(self)

    async def connect(self):
        pass

    async def change_current_directory(self, cwd, language):
        from errors import ExecutionError

        raise ExecutionError("no such directory")

    async def close(self):
        self.closed = True


messaging = types.ModuleType("messaging")
messaging.ContextWebSocket = FakeWebSocket
sys.modules.setdefault("messaging", messaging)

import contexts  # noqa: E402
from errors import ExecutionError  # noqa: E402


class FakeResponse:
    is_success = True
    text = ""

    def json(self):
        return {"id": "session-1", "kernel": {"id": "context-1"}}


class FakeClient:
    def __init__(self):
        self.deleted = []

    async def post(self, url, json=None):
        return FakeResponse()

    async def delete(self, url):
        self.deleted.append(url)
        return FakeResponse()


def test_failed_cwd_raises_and_cleans_up_the_context():
    FakeWebSocket.instances = []
    client = FakeClient()
    websockets = {}

    with pytest.raises(ExecutionError, match="Failed to set working directory"):
        asyncio.run(contexts.create_context(client, websockets, "python", "/missing"))

    assert websockets == {}
    assert FakeWebSocket.instances[0].closed is True
    assert client.deleted and client.deleted[0].endswith("/api/kernels/context-1")
