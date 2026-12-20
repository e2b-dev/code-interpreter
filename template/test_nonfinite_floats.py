import importlib.util
import json
from pathlib import Path

import pandas as pd
from IPython.core.interactiveshell import InteractiveShell


def load_formatter():
    InteractiveShell.instance()
    path = Path(__file__).parent / "startup_scripts" / "0002_data.py"
    spec = importlib.util.spec_from_file_location("e2b_data_formatter", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.E2BDataFormatter(parent=InteractiveShell.instance().display_formatter)


def test_nan_and_inf_become_null():
    formatter = load_formatter()
    frame = pd.DataFrame({"a": [1.0, float("nan"), float("inf"), float("-inf")]})

    result = formatter(frame)

    assert result == {"a": [1.0, None, None, None]}
    json.dumps(result, allow_nan=False)
