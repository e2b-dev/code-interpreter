import datetime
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


def test_date_columns_are_json_serializable():
    formatter = load_formatter()
    frame = pd.DataFrame(
        {"date_col": [datetime.date(2024, 1, 29), datetime.date(2024, 1, 28)]}
    )

    result = formatter(frame)

    assert result == {"date_col": ["2024-01-29", "2024-01-28"]}
    json.dumps(result)


def test_timestamp_columns_stay_isoformat():
    formatter = load_formatter()
    frame = pd.DataFrame({"datetime_col": [pd.Timestamp("2024-01-29 14:30:00")]})

    result = formatter(frame)

    assert result == {"datetime_col": ["2024-01-29T14:30:00"]}
    json.dumps(result)
