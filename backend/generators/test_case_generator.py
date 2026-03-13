import uuid
from datetime import datetime, UTC

from storage import store
from ai.gemini_client import get_gemini_client


class TestCaseGenerator:
    async def generate(
        self,
        document_id: str,
        test_levels: list[str],
        test_types: list[str],
        coverage: str,
        framework_preference: str | None = None,
    ) -> dict:
        analysis = store.get_analysis(document_id)
        if not analysis:
            raise ValueError("Document analysis not found")

        requirements = analysis.get("requirements", [])
        normalized_test_types = test_types or ["positive", "negative", "boundary"]
        normalized_test_levels = test_levels or ["integration", "e2e"]

        try:
            # Try Gemini-powered test case generation
            gemini = get_gemini_client()
            gemini_result = await gemini.generate_test_cases(
                requirements=requirements,
                test_levels=normalized_test_levels,
                test_types=normalized_test_types,
                coverage=coverage
            )
            
            if "test_cases" in gemini_result:
                test_cases = gemini_result.get("test_cases", [])
                if test_cases:
                    # Normalize Gemini test cases
                    test_cases = self._normalize_gemini_test_cases(test_cases, framework_preference)
                    
                    job_id = str(uuid.uuid4())
                    coverage_info = gemini_result.get("coverage_metrics", {
                        "requirements_count": len(requirements),
                        "requirements_covered": len(set(tc.get("requirement_id") for tc in test_cases)),
                        "coverage_percentage": 100,
                    })
                    
                    return {
                        "job_id": job_id,
                        "test_cases": test_cases,
                        "traceability": self._build_traceability(test_cases),
                        "coverage": coverage_info,
                        "generation_mode": "gemini_ai"
                    }
        except Exception as e:
            print(f"Gemini test generation failed: {e}, falling back to template-based generation")

        # Fallback to template-based generation
        test_cases: list[dict] = []
        traceability: list[dict] = []
        case_counter = 1

        for requirement in requirements:
            for test_type in normalized_test_types:
                tc_id = f"TC-{case_counter:04d}"
                test_case = {
                    "test_case_id": tc_id,
                    "requirement_id": requirement.get("requirement_id", "REQ-UNK"),
                    "title": f"{test_type.replace('_', ' ').title()} - {requirement.get('title', 'Requirement')[:70]}",
                    "scenario": requirement.get("description", "Validate requirement behavior."),
                    "priority": requirement.get("priority", "medium"),
                    "test_type": test_type,
                    "test_level": normalized_test_levels[0],
                    "preconditions": ["System is available"],
                    "test_steps": self._build_steps(test_type),
                    "expected_result": self._expected_result(test_type),
                    "metadata": {
                        "generation_mode": "fallback_template",
                        "generated_at": datetime.now(UTC).isoformat(),
                        "framework_preference": framework_preference,
                    },
                }
                test_cases.append(test_case)
                traceability.append({
                    "requirement_id": requirement.get("requirement_id", "REQ-UNK"),
                    "test_case_id": tc_id,
                    "coverage": "full",
                })
                case_counter += 1

        job_id = str(uuid.uuid4())
        coverage_info = {
            "requirements_count": len(requirements),
            "test_cases_count": len(test_cases),
            "test_types": normalized_test_types,
            "test_levels": normalized_test_levels,
            "coverage": coverage,
        }

        return {
            "job_id": job_id,
            "test_cases": test_cases,
            "traceability": traceability,
            "coverage": coverage_info,
            "generation_mode": "fallback_template"
        }
    
    @staticmethod
    def _normalize_gemini_test_cases(gemini_cases: list[dict], framework_preference: str | None = None) -> list[dict]:
        """Normalize Gemini-generated test cases to standard format."""
        normalized = []
        for tc in gemini_cases:
            # Convert steps format if needed
            steps = tc.get("steps", [])
            if steps and isinstance(steps[0], dict) and "step_number" not in steps[0]:
                steps = [{"step_number": i+1, "action": s.get("action", ""), "test_data": "N/A"} for i, s in enumerate(steps)]
            
            normalized.append({
                "test_case_id": tc.get("test_case_id", "TC-UNK"),
                "requirement_id": tc.get("requirement_id", "REQ-UNK"),
                "title": tc.get("title", "Test Case"),
                "description": tc.get("description", ""),
                "scenario": tc.get("description", ""),
                "priority": tc.get("priority", "medium"),
                "test_type": tc.get("test_type", "positive"),
                "test_level": "integration",
                "preconditions": tc.get("preconditions", ["System is available"]),
                "test_steps": steps,
                "expected_result": "\n".join(s.get("expected_result", "") for s in steps if s.get("expected_result")),
                "postconditions": tc.get("postconditions", ""),
                "metadata": {
                    "generation_mode": "gemini_ai",
                    "generated_at": datetime.now(UTC).isoformat(),
                    "framework_preference": framework_preference,
                },
            })
        return normalized
    
    @staticmethod
    def _build_traceability(test_cases: list[dict]) -> list[dict]:
        """Build traceability matrix from test cases."""
        return [
            {
                "requirement_id": tc.get("requirement_id", "REQ-UNK"),
                "test_case_id": tc.get("test_case_id", "TC-UNK"),
                "coverage": "full",
            }
            for tc in test_cases
        ]

    @staticmethod
    def _build_steps(test_type: str) -> list[dict]:
        if test_type == "negative":
            return [
                {"step_number": 1, "action": "Open target screen", "test_data": "N/A"},
                {"step_number": 2, "action": "Enter invalid input", "test_data": "Invalid sample"},
                {"step_number": 3, "action": "Submit and observe validation", "test_data": "N/A"},
            ]
        if test_type == "boundary":
            return [
                {"step_number": 1, "action": "Open target screen", "test_data": "N/A"},
                {"step_number": 2, "action": "Enter boundary value", "test_data": "Boundary sample"},
                {"step_number": 3, "action": "Submit request", "test_data": "N/A"},
            ]
        if test_type == "error_handling":
            return [
                {"step_number": 1, "action": "Trigger recoverable error path", "test_data": "Fault sample"},
                {"step_number": 2, "action": "Observe system behavior", "test_data": "N/A"},
                {"step_number": 3, "action": "Verify graceful handling", "test_data": "N/A"},
            ]
        return [
            {"step_number": 1, "action": "Open target screen", "test_data": "N/A"},
            {"step_number": 2, "action": "Enter valid input", "test_data": "Valid sample"},
            {"step_number": 3, "action": "Submit request", "test_data": "N/A"},
        ]

    @staticmethod
    def _expected_result(test_type: str) -> str:
        if test_type == "negative":
            return "System blocks invalid input and displays validation message."
        if test_type == "boundary":
            return "System handles boundary value correctly without unexpected failures."
        if test_type == "error_handling":
            return "System handles error gracefully and remains stable."
        return "System processes the request successfully with expected output."
