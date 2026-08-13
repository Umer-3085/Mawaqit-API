from pydantic import BaseModel, Field
from typing import Optional


class VerseTextResponse(BaseModel):
    surah_number: int
    verse_number: int
    detail_id: int
    verse_translation: str
    verse_tafseer: Optional[str] = None

    class Config:
        from_attributes = True


class VerseTextList(BaseModel):
    items: list[VerseTextResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class VerseTextUpsert(BaseModel):
    verse_translation: Optional[str] = None
    verse_tafseer: Optional[str] = None


class VerseTextBulkItem(BaseModel):
    verse_number: int = Field(..., ge=1)
    verse_translation: Optional[str] = None
    verse_tafseer: Optional[str] = None


class VerseTextBulkUpsert(BaseModel):
    surah_number: int = Field(..., ge=1, le=114)
    detail_id: int = Field(..., ge=1)
    items: list[VerseTextBulkItem] = Field(..., min_length=1)
