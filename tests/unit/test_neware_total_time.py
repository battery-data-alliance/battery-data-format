"""Neware ``Total Time`` is elapsed time, not a date and time (issue #154)."""

from __future__ import annotations

from pathlib import Path

import bdf


def test_neware_total_time_reads_elapsed_clock_text(tmp_path: Path) -> None:
    path = tmp_path / "neware.csv"
    path.write_text(
        "Date,Total Time,Cycle,Step,Record,Voltage(V),Current(A)\n"
        "2026-01-01 10:00:00,29:10:30.800,1,1,1,3.8,0.1\n"
        "2026-01-01 10:00:01,29:10:31.800,1,1,2,3.8,0.1\n"
        "2026-01-01 10:00:02,30:00:00.000,1,1,3,3.8,0.1\n"
    )
    df, _ = bdf.read(path, validate=False)
    assert df["Test Time / s"].to_list() == [105030.8, 105031.8, 108000.0]
