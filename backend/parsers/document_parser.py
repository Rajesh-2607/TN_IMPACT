import json
from fastapi import UploadFile


class DocumentParser:
    async def parse(self, file: UploadFile, file_bytes: bytes) -> dict:
        filename = (file.filename or "").lower()

        if filename.endswith((".txt", ".md", ".csv", ".yaml", ".yml", ".docx", ".pdf")):
            text = file_bytes.decode("utf-8", errors="ignore")
        elif filename.endswith(".json"):
            try:
                parsed = json.loads(file_bytes.decode("utf-8", errors="ignore"))
                text = json.dumps(parsed, indent=2)
            except Exception:
                text = file_bytes.decode("utf-8", errors="ignore")
        else:
            text = file_bytes.decode("utf-8", errors="ignore")

        return {"filename": file.filename, "text": text}
