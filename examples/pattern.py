#!/usr/bin/env python3
"""Summarize an IntelOwl job result without calling the API.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"id":7,"status":"completed","analyzers":["dns","urlscan"]}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"job_id": data["id"], "status": data.get("status", ""), "analyzer_count": len(data.get("analyzers", []))}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
