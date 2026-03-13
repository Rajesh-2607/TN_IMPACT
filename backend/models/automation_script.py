from typing import Any
from pydantic import BaseModel, Field


class ScriptGenerationRequest(BaseModel):
    test_case_ids: list[str] = Field(default_factory=list)
    framework: str = "selenium"
    language: str = "python"
    pattern: str = "page_object"
    include_setup: bool = True


class ScriptGenerationResponse(BaseModel):
    script_id: str
    status: str
    files: list[dict[str, Any]]
    download_url: str
    framework: str
    language: str
