import os

from dotenv import load_dotenv
from e2b import Template, default_build_logger
from template import make_template

load_dotenv()

skip_cache = os.getenv("SKIP_CACHE", "false").lower() == "true"

namespace = os.getenv("E2B_TEMPLATE_NAMESPACE")
name = "code-interpreter-v1"

Template.build(
    make_template(),
    name=f"{namespace}/{name}" if namespace else name,
    cpu_count=2,
    memory_mb=2048,
    skip_cache=skip_cache,
    on_build_logs=default_build_logger(),
)
