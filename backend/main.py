"""
AI TestGen - Backend API
Main FastAPI application entry point
"""
from pathlib import Path
from typing import List, Optional
import logging

import uvicorn
from fastapi import Body, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from config import settings
from models.test_case import TestCaseRequest, TestCaseResponse
from models.automation_script import ScriptGenerationRequest, ScriptGenerationResponse
from parsers.document_parser import DocumentParser
from ai.requirement_analyzer import RequirementAnalyzer
from generators.test_case_generator import TestCaseGenerator
from generators.automation_generator import AutomationScriptGenerator
from utils.security import validate_file, scan_for_sensitive_data
from utils.exporters import export_to_excel, export_to_json
from storage import store


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI TestGen API",
    description="AI-Powered Test Case and Automation Script Generator",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

document_parser = DocumentParser()
requirement_analyzer = RequirementAnalyzer()
test_case_generator = TestCaseGenerator()
automation_generator = AutomationScriptGenerator()


@app.get("/")
async def root():
    return {"status": "healthy", "service": "AI TestGen API", "version": "1.0.0"}


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "components": {"api": "operational", "generation": "operational", "storage": "operational"},
    }


@app.post("/api/v1/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    project_id: Optional[str] = None,
    document_type: str = "brd",
):
    try:
        file_bytes = await file.read()
        await validate_file(file, file_bytes)
        parsed_content = await document_parser.parse(file, file_bytes)

        findings = scan_for_sensitive_data(parsed_content)
        if findings["has_sensitive_data"]:
            parsed_content["text"] = findings["masked_content"]

        analysis_result = await requirement_analyzer.analyze(parsed_content, document_type=document_type)
        store.save_analysis(analysis_result["document_id"], analysis_result)

        return {
            "document_id": analysis_result["document_id"],
            "filename": file.filename,
            "status": "parsed",
            "requirements_count": len(analysis_result["requirements"]),
            "features_identified": analysis_result["features"],
            "requirements": analysis_result["requirements"],
            "metadata": {
                "document_type": document_type,
                "project_id": project_id,
                "parsed_at": analysis_result["timestamp"],
            },
        }
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error processing document")
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/api/v1/testcases/generate", response_model=TestCaseResponse)
async def generate_test_cases(request: TestCaseRequest):
    try:
        generated = await test_case_generator.generate(
            document_id=request.document_id,
            test_levels=request.test_levels,
            test_types=request.test_types,
            coverage=request.coverage,
            framework_preference=request.framework_preference,
        )
        store.save_test_cases(generated["job_id"], generated)
        return TestCaseResponse(
            job_id=generated["job_id"],
            status="completed",
            test_cases=generated["test_cases"],
            coverage_metrics=generated["coverage"],
            traceability_matrix=generated["traceability"],
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except Exception as exc:
        logger.exception("Error generating test cases")
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/api/v1/scripts/generate", response_model=ScriptGenerationResponse)
async def generate_automation_scripts(request: ScriptGenerationRequest):
    try:
        scripts = await automation_generator.generate(
            test_case_ids=request.test_case_ids,
            framework=request.framework,
            language=request.language,
            pattern=request.pattern,
            include_setup=request.include_setup,
        )
        return ScriptGenerationResponse(
            script_id=scripts["script_id"],
            status="completed",
            files=scripts["files"],
            download_url=f"/api/v1/scripts/download/{scripts['script_id']}",
            framework=request.framework,
            language=request.language,
        )
    except Exception as exc:
        logger.exception("Error generating scripts")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/api/v1/scripts/download/{script_id}")
async def download_scripts(script_id: str):
    file_path = Path(settings.OUTPUT_DIRECTORY) / f"{script_id}.zip"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Scripts not found")
    return FileResponse(path=file_path, filename=f"automation_scripts_{script_id}.zip", media_type="application/zip")


@app.post("/api/v1/testcases/export/{format}")
async def export_test_cases(
    format: str,
    test_case_ids: List[str] = Body(...),
    include_traceability: bool = True,
):
    try:
        if format == "excel":
            file_path = await export_to_excel(test_case_ids, include_traceability)
            media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            filename = "test_cases.xlsx"
        elif format == "json":
            file_path = await export_to_json(test_case_ids, include_traceability)
            media_type = "application/json"
            filename = "test_cases.json"
        else:
            raise HTTPException(status_code=400, detail=f"Unsupported format: {format}")

        return FileResponse(path=file_path, filename=filename, media_type=media_type)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error exporting test cases")
        raise HTTPException(status_code=500, detail=str(exc))


if __name__ == "__main__":
    uvicorn.run("main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)
