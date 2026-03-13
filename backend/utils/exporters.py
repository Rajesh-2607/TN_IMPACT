import csv
import json
from pathlib import Path
from datetime import datetime

from config import settings
from storage import store


def _collect_test_cases(test_case_ids: list[str]) -> list[dict]:
    all_cases: list[dict] = []
    for job in store.test_cases.values():
        all_cases.extend(job.get("test_cases", []))
    if not test_case_ids:
        return all_cases
    requested = set(test_case_ids)
    return [tc for tc in all_cases if tc.get("test_case_id") in requested]


async def export_to_excel(test_case_ids: list[str], include_traceability: bool = True) -> str:
    out_dir = Path(settings.OUTPUT_DIRECTORY)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"test_cases_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

    test_cases = _collect_test_cases(test_case_ids)
    with path.open("w", newline="", encoding="utf-8") as file_handle:
        writer = csv.writer(file_handle)
        headers = ["test_case_id", "title", "test_type", "priority", "requirement_id", "expected_result"]
        writer.writerow(headers)
        for tc in test_cases:
            writer.writerow([
                tc.get("test_case_id", ""),
                tc.get("title", ""),
                tc.get("test_type", ""),
                tc.get("priority", ""),
                tc.get("requirement_id", "") if include_traceability else "",
                tc.get("expected_result", ""),
            ])
    return str(path)


async def export_to_json(test_case_ids: list[str], include_traceability: bool = True) -> str:
    out_dir = Path(settings.OUTPUT_DIRECTORY)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"test_cases_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    test_cases = _collect_test_cases(test_case_ids)
    if not include_traceability:
        for test_case in test_cases:
            test_case.pop("requirement_id", None)

    with path.open("w", encoding="utf-8") as file_handle:
        json.dump({"test_cases": test_cases}, file_handle, indent=2)
    return str(path)
