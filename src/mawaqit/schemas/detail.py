from pydantic import BaseModel, Field
from typing import Optional, Literal


class TranslationTafseerDetailCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    lang: str = Field(..., min_length=2, max_length=2)
    author: str = Field(..., min_length=1, max_length=100)
    direction: Optional[Literal["ltr", "rtl"]] = None
    description: Optional[str] = None


class TranslationTafseerDetailUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    lang: Optional[str] = Field(None, min_length=2, max_length=2)
    author: Optional[str] = Field(None, min_length=1, max_length=100)
    direction: Optional[Literal["ltr", "rtl"]] = None
    description: Optional[str] = None


class TranslationTafseerDetailResponse(BaseModel):
    id: int
    title: str
    lang: str
    author: str
    direction: Optional[Literal["ltr", "rtl"]] = None
    description: Optional[str] = None

    class Config:
        from_attributes = True


class TranslationTafseerDetailSimple(BaseModel):
    id: int
    title: str
    lang: str

    class Config:
        from_attributes = True


class TranslationTafseerDetailList(BaseModel):
    items: list[TranslationTafseerDetailResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
