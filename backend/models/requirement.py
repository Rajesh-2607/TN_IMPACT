from pydantic import BaseModel


class RequirementDocument(BaseModel):
    document_id: str
    requirements: list[dict]
