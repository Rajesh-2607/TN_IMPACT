"""Google Gemini 2.5 Flash API Client with Quota-Aware Fallback"""
import google.generativeai as genai
from config import settings
import json


class GeminiClient:
    """Gemini client with automatic fallback on quota/errors."""
    
    def __init__(self):
        self.enabled = False
        self.api_key = settings.GEMINI_API_KEY
        self.model_name = settings.GEMINI_MODEL
        
        if self.api_key and self.api_key != "your_gemini_api_key_here":
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel(self.model_name)
                print("\n" + "="*70)
                print(f"✅ [GEMINI] Successfully connected to {self.model_name}")
                print("="*70 + "\n")
                self.enabled = True
            except Exception as e:
                print("\n" + "="*70)
                print(f"❌ [GEMINI] Initialization failed: {e}")
                print("⏳ [FALLBACK] Using deterministic regex-based generation")
                print("="*70 + "\n")
                self.enabled = False
        else:
            print("\n" + "="*70)
            print("⏳ [FALLBACK] Gemini API key not configured")
            print("   Using fast deterministic regex-based generation")
            print("="*70 + "\n")
            self.enabled = False
    
    async def extract_requirements(self, content: str, document_type: str) -> dict:
        """Extract requirements using Gemini 2.5 Flash."""
        if not self.enabled:
            return {}
        
        try:
            prompt = f"""Analyze this {document_type} document and extract all requirements.

Document:
{content}

Return ONLY valid JSON:
{{"requirements": [{{"id": "REQ-001", "title": "...", "description": "...", "feature": "...", "priority": "high|medium|low", "test_focus": "..."}}], "summary": "..."}}"""

            response = self.model.generate_content(prompt)
            return self._parse_json_response(response.text)
        except Exception as e:
            self._log_quota_error("extract_requirements", e)
            return {}
    
    async def generate_test_cases(self, requirements: list[dict], test_levels: list[str], test_types: list[str], coverage: str) -> dict:
        """Generate test cases using Gemini 2.5 Flash."""
        if not self.enabled:
            return {}
        
        try:
            reqs_text = "\n".join([f"- {req.get('title', '')}" for req in requirements])
            
            prompt = f"""Generate {coverage} test cases for requirements:
{reqs_text}

Test Levels: {', '.join(test_levels)}
Test Types: {', '.join(test_types)}

Return ONLY valid JSON with test_cases array and coverage_metrics."""

            response = self.model.generate_content(prompt)
            return self._parse_json_response(response.text)
        except Exception as e:
            self._log_quota_error("generate_test_cases", e)
            return {}
    
    async def generate_automation_scripts(self, test_cases: list[dict], framework: str, language: str, pattern: str) -> dict:
        """Generate automation scripts using Gemini 2.5 Flash."""
        if not self.enabled:
            return {}
        
        try:
            tests_text = "\n".join([f"- {t.get('title', '')}" for t in test_cases])
            
            prompt = f"""Generate {language} automation scripts using {framework} for:
{tests_text}

Design Pattern: {pattern}

Return ONLY valid JSON with scripts array, helper_code, and readme."""

            response = self.model.generate_content(prompt)
            return self._parse_json_response(response.text)
        except Exception as e:
            self._log_quota_error("generate_automation_scripts", e)
            return {}
    
    @staticmethod
    def _log_quota_error(operation: str, error: Exception):
        """Log API errors with quota awareness."""
        error_str = str(error)
        
        if "429" in error_str or "quota" in error_str.lower():
            print("\n" + "="*70)
            print(f"⚠️  [QUOTA LIMIT] Gemini API quota exceeded ({operation})")
            print("💡 Free tier: 2 requests/min, 1 request/time")
            print("⏳ [FALLBACK]  Switching to deterministic regex-based generation")
            print("="*70 + "\n")
        else:
            print("\n" + "="*70)
            print(f"❌ [API ERROR] {operation}: {error_str[:80]}")
            print("⏳ [FALLBACK] Using deterministic regex-based generation")
            print("="*70 + "\n")
    
    @staticmethod
    def _parse_json_response(text: str) -> dict:
        """Extract JSON from Gemini response."""
        # Try markdown code blocks
        if "```json" in text:
            try:
                start = text.find("```json") + 7
                end = text.find("```", start)
                if end > start:
                    return json.loads(text[start:end].strip())
            except (json.JSONDecodeError, ValueError):
                pass
        
        # Try regular code blocks
        if "```" in text:
            try:
                start = text.find("```") + 3
                newline_pos = text.find("\n", start)
                if newline_pos > start:
                    start = newline_pos + 1
                end = text.find("```", start)
                if end > start:
                    return json.loads(text[start:end].strip())
            except (json.JSONDecodeError, ValueError):
                pass
        
        # Try direct JSON
        try:
            start = text.find("{")
            end = text.rfind("}") + 1
            if start >= 0 and end > start:
                return json.loads(text[start:end])
        except (json.JSONDecodeError, ValueError):
            pass
        
        return {}


_gemini_client = None

def get_gemini_client() -> GeminiClient:
    """Get or create Gemini client singleton."""
    global _gemini_client
    if _gemini_client is None:
        _gemini_client = GeminiClient()
    return _gemini_client
