import re
import uuid
from datetime import datetime, UTC
from ai.gemini_client import get_gemini_client


class RequirementAnalyzer:
    async def analyze(self, content: dict, document_type: str = "brd") -> dict:
        text = (content.get("text") or "").strip()
        document_id = str(uuid.uuid4())

        try:
            # Try Gemini-powered analysis
            gemini = get_gemini_client()
            gemini_result = await gemini.extract_requirements(text, document_type)
            
            if "error" not in gemini_result or "requirements" in gemini_result:
                requirements = gemini_result.get("requirements", [])
                if requirements:
                    # Enhance requirements with standardized format
                    requirements = self._normalize_requirements(requirements)
                    features = sorted({req.get("feature", "General") for req in requirements})
                    
                    return {
                        "document_id": document_id,
                        "document_type": document_type,
                        "features": features,
                        "requirements": requirements,
                        "timestamp": datetime.now(UTC).isoformat(),
                        "analysis_mode": "gemini_ai"
                    }
        except Exception as e:
            print(f"Gemini analysis failed: {e}, falling back to regex extraction")
        
        # Fallback to regex-based extraction
        requirements = self._extract_requirements(text)
        features = sorted({req["feature"] for req in requirements})

        return {
            "document_id": document_id,
            "document_type": document_type,
            "features": features,
            "requirements": requirements,
            "timestamp": datetime.now(UTC).isoformat(),
            "analysis_mode": "regex_fallback"
        }
    
    @staticmethod
    def _normalize_requirements(gemini_requirements: list[dict]) -> list[dict]:
        """Normalize Gemini requirements to standard format."""
        normalized = []
        for idx, req in enumerate(gemini_requirements, 1):
            normalized.append({
                "requirement_id": req.get("id", f"REQ-{idx:03d}"),
                "title": req.get("title", "")[:90],
                "description": req.get("description", ""),
                "feature": req.get("feature", "General"),
                "priority": req.get("priority", "medium"),
                "acceptance_criteria": [
                    {
                        "id": f"{req.get('id', f'REQ-{idx:03d}')}-AC-01",
                        "description": req.get("test_focus", req.get("description", ""))
                    }
                ],
            })
        return normalized

    def _extract_requirements(self, text: str) -> list[dict]:
        lines = [line.strip("- •\t ") for line in text.splitlines() if line.strip()]
        pattern = re.compile(r"\b(must|should|shall|required|allow|able to|validate|support|prevent)\b", re.IGNORECASE)
        candidates = [line for line in lines if pattern.search(line)]

        if not candidates:
            candidates = lines[:8]

        requirements: list[dict] = []
        for index, line in enumerate(candidates[:12], start=1):
            feature = self._guess_feature(line)
            requirements.append(
                {
                    "requirement_id": f"REQ-{index:03d}",
                    "title": line[:90],
                    "description": line,
                    "feature": feature,
                    "priority": "high" if any(k in line.lower() for k in ["must", "required", "shall"]) else "medium",
                    "acceptance_criteria": [{"id": f"AC-{index:03d}-01", "description": line}],
                }
            )

        if not requirements:
            requirements = [{
                "requirement_id": "REQ-001",
                "title": "Basic document processing",
                "description": "System should parse uploaded documents and extract requirements.",
                "feature": "Document Processing",
                "priority": "high",
                "acceptance_criteria": [{"id": "AC-001-01", "description": "Document upload and parsing succeeds."}],
            }]

        return requirements

    @staticmethod
    def _guess_feature(line: str) -> str:
        lower = line.lower()
        if any(k in lower for k in ["login", "password", "auth", "session"]):
            return "User Authentication"
        if any(k in lower for k in ["api", "endpoint", "request", "response"]):
            return "API Behavior"
        if any(k in lower for k in ["error", "fail", "invalid", "exception"]):
            return "Error Handling"
        if any(k in lower for k in ["report", "export", "download"]):
            return "Reporting"
        return "General"
