from dataclasses import dataclass, field


@dataclass
class InMemoryStore:
    analyses: dict = field(default_factory=dict)
    test_cases: dict = field(default_factory=dict)
    scripts: dict = field(default_factory=dict)

    def save_analysis(self, document_id: str, payload: dict) -> None:
        self.analyses[document_id] = payload

    def get_analysis(self, document_id: str) -> dict | None:
        return self.analyses.get(document_id)

    def save_test_cases(self, job_id: str, payload: dict) -> None:
        self.test_cases[job_id] = payload

    def save_scripts(self, script_id: str, payload: dict) -> None:
        self.scripts[script_id] = payload


store = InMemoryStore()
