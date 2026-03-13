import uuid
import zipfile
from pathlib import Path

from config import settings
from storage import store
from ai.gemini_client import get_gemini_client


class AutomationScriptGenerator:
    async def generate(
        self,
        test_case_ids: list[str],
        framework: str,
        language: str,
        pattern: str,
        include_setup: bool,
    ) -> dict:
        script_id = str(uuid.uuid4())
        output_dir = Path(settings.OUTPUT_DIRECTORY)
        output_dir.mkdir(parents=True, exist_ok=True)
        zip_path = output_dir / f"{script_id}.zip"

        # Collect test cases from storage
        test_cases = []
        for tc_id in (test_case_ids or ["TC-0001"]):
            tc_data = store.test_cases.get(tc_id)
            if tc_data:
                test_cases.append(tc_data)

        files: list[dict] = []
        script_code_map = {}
        
        try:
            # Try Gemini-powered script generation
            gemini = get_gemini_client()
            gemini_result = await gemini.generate_automation_scripts(
                test_cases=test_cases,
                framework=framework,
                language=language,
                pattern=pattern
            )
            
            if "scripts" in gemini_result:
                scripts = gemini_result.get("scripts", [])
                helper_code = gemini_result.get("helper_code", "")
                
                with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                    # Write README
                    readme = gemini_result.get("readme", "")
                    if not readme:
                        readme = self._readme(framework, language, pattern, include_setup, test_case_ids)
                    archive.writestr("README.txt", readme)
                    files.append({"name": "README.txt"})
                    
                    # Write setup/teardown if available
                    if gemini_result.get("setup_teardown"):
                        archive.writestr("conftest.py" if language == "python" else "setup.js", 
                                       gemini_result["setup_teardown"])
                        files.append({"name": "conftest.py" if language == "python" else "setup.js"})
                    
                    # Write individual test scripts
                    for idx, script in enumerate(scripts, 1):
                        ext = self._extension(language)
                        tc_id = script.get("test_case_id", f"TC-{idx:03d}")
                        filename = script.get("filename", f"test_{idx:03d}_{tc_id.lower().replace('-', '_')}.{ext}")
                        code = script.get("code", "")
                        
                        archive.writestr(filename, code)
                        files.append({"name": filename})
                        script_code_map[tc_id] = code
                    
                    # Write helper code if available
                    if helper_code:
                        helper_filename = "helpers.py" if language == "python" else "helpers.js"
                        archive.writestr(helper_filename, helper_code)
                        files.append({"name": helper_filename})
                
                payload = {
                    "script_id": script_id,
                    "status": "completed",
                    "files": files,
                    "zip_path": str(zip_path),
                    "framework": framework,
                    "language": language,
                    "generation_mode": "gemini_ai"
                }
                store.save_scripts(script_id, payload)
                return payload
        except Exception as e:
            print(f"Gemini script generation failed: {e}, falling back to template-based generation")

        # Fallback to template-based script generation
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("README.txt", self._readme(framework, language, pattern, include_setup, test_case_ids))
            files.append({"name": "README.txt"})

            for index, tc_id in enumerate(test_case_ids or ["TC-0001"], start=1):
                ext = self._extension(language)
                name = f"tests/test_{index:03d}_{tc_id.lower().replace('-', '_')}.{ext}"
                archive.writestr(name, self._script_template(tc_id, framework, language))
                files.append({"name": name})

        payload = {
            "script_id": script_id,
            "status": "completed",
            "files": files,
            "zip_path": str(zip_path),
            "framework": framework,
            "language": language,
            "generation_mode": "fallback_template"
        }
        store.save_scripts(script_id, payload)
        return payload

    @staticmethod
    def _extension(language: str) -> str:
        return {
            "python": "py",
            "javascript": "js",
            "typescript": "ts",
            "java": "java",
            "csharp": "cs",
        }.get(language, "txt")

    @staticmethod
    def _readme(framework: str, language: str, pattern: str, include_setup: bool, test_case_ids: list[str]) -> str:
        return (
            f"Framework: {framework}\\n"
            f"Language: {language}\\n"
            f"Pattern: {pattern}\\n"
            f"Include setup: {include_setup}\\n"
            f"Test cases: {', '.join(test_case_ids)}\\n"
        )

    @staticmethod
    def _script_template(test_case_id: str, framework: str, language: str) -> str:
        if language == "python":
            return (
                "def test_case_execution():\\n"
                f"    # Generated for {test_case_id}\\n"
                f"    # Framework: {framework}\\n"
                "    assert True\\n"
            )
        return (
            f"// Generated for {test_case_id}\\n"
            f"// Framework: {framework}\\n"
            "export const run = () => true;\\n"
        )
