"""Entry point for Kpi Sheet."""
from __future__ import annotations

import os
from pathlib import Path


class KpiSheet:
    """Reads its settings and processes a data folder."""

    def __init__(self, data_dir: str) -> None:
        self._data_dir = Path(data_dir)
        self._token = os.environ.get("KPI_SHEET_TOKEN", "")

    def run(self) -> int:
        items = list(self._data_dir.glob("*.json"))
        return len(items)


def main() -> None:
    app = KpiSheet(data_dir=".")
    print(app.run())


if __name__ == "__main__":
    main()
