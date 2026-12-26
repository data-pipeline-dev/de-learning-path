"""Module 11 — Airflow practice helper functions.""" 
from datetime import datetime
from pathlib import Path


def xcom_metadata(row_count, output_path):
    """Build a compact XCom payload. Never place DataFrames or file contents in XCom."""
    raise NotImplementedError


def get_data_interval(context):
    """Return (data_interval_start, data_interval_end) from Airflow task context."""
    raise NotImplementedError


def catchup_disabled(dag):
    """Return True when DAG catchup is disabled."""
    raise NotImplementedError


def retryable_error(error):
    """Return True only for temporary connection/timeout failures."""
    raise NotImplementedError


def file_is_ready(path):
    """Return True only when a regular file exists at path."""
    raise NotImplementedError


def quality_gate(blocking_checks_passed, reconciliation_passed):
    """Allow publish only when both conditions are True."""
    raise NotImplementedError


def shared_artifact_exists(path):
    """Return True when the worker-visible shared artifact exists."""
    raise NotImplementedError
