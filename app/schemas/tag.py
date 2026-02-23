from pydantic import BaseModel


class TagCreateRequest(BaseModel):
    name: str
    slug: str | None = None


class TagResponse(BaseModel):
    id: int
    name: str
    slug: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "name": "Technology",
                    "slug": "technology-by-chesnok",
                }
            ]
        }
    }
