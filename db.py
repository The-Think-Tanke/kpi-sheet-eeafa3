"""Load settings from the environment."""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class Settings:
    endpoint: str
    token: str

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            endpoint=os.environ.get("KPI_SHEET_ENDPOINT", "http://localhost:8000"),
            token=os.environ.get("KPI_SHEET_TOKEN", ""),
        )
