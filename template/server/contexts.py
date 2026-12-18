import logging
import uuid
from typing import Optional

from api.models.context import Context

from consts import JUPYTER_BASE_URL
from errors import ExecutionError
from messaging import ContextWebSocket

logger = logging.Logger(__name__)


def get_kernel_for_language(language: str) -> str:
    if language == "typescript":
        return "javascript"

    return language


def normalize_language(language: Optional[str]) -> str:
    if not language:
        return "python"

    language = language.lower().strip()

    if language == "js":
        return "javascript"

    if language == "ts":
        return "typescript"

    return language


async def create_context(client, websockets: dict, language: str, cwd: str) -> Context:
    data = {
        "path": str(uuid.uuid4()),
        "kernel": {"name": get_kernel_for_language(language)},
        "type": "notebook",
        "name": str(uuid.uuid4()),
    }
    logger.debug(f"Creating new {language} context")

    response = await client.post(f"{JUPYTER_BASE_URL}/api/sessions", json=data)

    if not response.is_success:
        raise Exception(
            f"Failed to create context: {response.text}",
        )

    session_data = response.json()
    session_id = session_data["id"]
    context_id = session_data["kernel"]["id"]

    logger.debug(f"Created context {context_id}")

    ws = ContextWebSocket(context_id, session_id, language, cwd)
    await ws.connect()
    websockets[context_id] = ws

    logger.info(f"Setting working directory to {cwd}")
    try:
        await ws.change_current_directory(cwd, language)
    except ExecutionError as error:
        # Callers expect a Context or an exception: the lifespan and
        # execution paths read context.id, so returning an HTTP response
        # here crashed them with an AttributeError. The half-created
        # context also stayed registered and listed, so clean it up and
        # let the caller turn the failure into its own error response.
        websockets.pop(context_id, None)
        try:
            await ws.close()
        except Exception:
            pass
        try:
            await client.delete(f"{JUPYTER_BASE_URL}/api/kernels/{context_id}")
        except Exception:
            pass
        raise ExecutionError("Failed to set working directory") from error

    return Context(language=language, id=context_id, cwd=cwd)
