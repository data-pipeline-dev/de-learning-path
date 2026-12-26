"""Starter API for the Orders Data Engineering capstone.

Implement each function using the supplied CSV files and the data contract.
The acceptance tests import this module directly.
"""
import json
import logging
import math
import re
import shutil
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = PROJECT_ROOT / "data"
STARTER = PROJECT_ROOT


def _safe_run_key(run_id: str) -> str:
    raise NotImplementedError


def extract(run_id: str) -> dict:
    raise NotImplementedError


def validate(extract_result: dict) -> dict:
    raise NotImplementedError


def transform(validation_result: dict) -> dict:
    raise NotImplementedError


def load(transform_result: dict) -> dict:
    raise NotImplementedError


def quality_check(load_result: dict) -> dict:
    raise NotImplementedError


def spark_mart(quality_result: dict) -> dict:
    raise NotImplementedError


def write_report(result: dict) -> dict:
    raise NotImplementedError
