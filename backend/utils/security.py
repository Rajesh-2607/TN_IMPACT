import re
from fastapi import HTTPException, UploadFile

from config import settings


async def validate_file(file: UploadFile, file_bytes: bytes) -> None:
    if not file.filename:
        raise HTTPException(status_code=400, detail="File name is required")

    max_size = settings.MAX_FILE_SIZE_MB * 1024 * 1024
    if len(file_bytes) > max_size:
        raise HTTPException(status_code=400, detail=f"File exceeds {settings.MAX_FILE_SIZE_MB}MB limit")


def scan_for_sensitive_data(parsed_content: dict) -> dict:
    text = parsed_content.get("text", "")
    warnings = []
    masked = text

    email_pattern = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    if email_pattern.search(masked):
        warnings.append("Email-like data masked")
        masked = email_pattern.sub("[MASKED_EMAIL]", masked)

    return {
        "has_sensitive_data": bool(warnings),
        "warnings": warnings,
        "masked_content": masked,
    }
