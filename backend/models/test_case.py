from typing import Any
from pydantic import BaseModel, Field


class TestCaseRequest(BaseModel):
    document_id: str
    test_levels: list[str] = Field(default_factory=lambda: ["integration", "e2e"])
    test_types: list[str] = Field(default_factory=lambda: ["positive", "negative", "boundary", "error_handling"])
    coverage: str = "comprehensive"
    framework_preference: str | None = None


class TestCaseResponse(BaseModel):
    job_id: str
    status: str
    test_cases: list[dict[str, Any]]
    coverage_metrics: dict[str, Any]
    traceability_matrix: list[dict[str, Any]]
