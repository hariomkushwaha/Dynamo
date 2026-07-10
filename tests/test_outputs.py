import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _expected():
    """Independently recompute the ground-truth stats from the log on disk.

    This deliberately mirrors the semantics described in instruction.md, not
    the agent's output, so a wrong or fabricated report.json cannot pass.
    """
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists():
    """The agent produced a report file at the declared artifact path."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"


def test_report_is_valid_json_object():
    """The report is parseable JSON containing the required keys."""
    try:
        data = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}")
    assert isinstance(data, dict), "report.json must be a JSON object"
    missing = REQUIRED_KEYS - data.keys()
    assert not missing, f"report.json is missing required keys: {sorted(missing)}"


def test_total_requests_is_correct():
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected()
    assert data.get("total_requests") == expected["total_requests"], (
        f"total_requests: expected {expected['total_requests']}, "
        f"got {data.get('total_requests')!r}"
    )


def test_unique_ips_is_correct():
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected()
    assert data.get("unique_ips") == expected["unique_ips"], (
        f"unique_ips: expected {expected['unique_ips']}, got {data.get('unique_ips')!r}"
    )


def test_top_path_is_correct():
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected()
    assert data.get("top_path") == expected["top_path"], (
        f"top_path: expected {expected['top_path']!r}, got {data.get('top_path')!r}"
    )
