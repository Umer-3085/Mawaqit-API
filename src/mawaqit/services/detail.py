from fastapi import HTTPException
from mawaqit.repositories.detail import TranslationTafseerDetailRepository
from mawaqit.models.detail import TranslationTafseerDetail


class TranslationTafseerDetailService:
    def __init__(self, repo: TranslationTafseerDetailRepository):
        self.repo = repo

    async def get_by_id(self, id: int) -> TranslationTafseerDetail:
        if id <= 0:
            raise HTTPException(status_code=400, detail="ID must be positive")
        detail = await self.repo.get_by_id(id)
        if not detail:
            raise HTTPException(status_code=404, detail="Translation/Tafseer detail not found")
        return detail

    async def get_all(
        self,
        page: int,
        page_size: int,
        lang: str | None,
        direction: str | None,
        author: str | None,
        search: str | None,
    ):
        if page < 1:
            page = 1
        if page_size < 1:
            page_size = 20
        if direction and direction not in ("ltr", "rtl"):
            raise HTTPException(status_code=400, detail="Direction must be 'ltr' or 'rtl'")
        return await self.repo.get_all(page, page_size, lang, direction, author, search)

    async def get_all_simple(self) -> list[TranslationTafseerDetail]:
        return await self.repo.get_all_simple()

    async def get_by_lang(
        self, lang: str, page: int, page_size: int
    ) -> list[TranslationTafseerDetail]:
        if not lang or len(lang) != 2:
            raise HTTPException(status_code=400, detail="Language code must be 2 characters")
        items, _ = await self.repo.get_by_lang(lang, page, page_size)
        return items

    async def get_by_direction(
        self, direction: str, page: int, page_size: int
    ) -> list[TranslationTafseerDetail]:
        if direction not in ("ltr", "rtl"):
            raise HTTPException(status_code=400, detail="Direction must be 'ltr' or 'rtl'")
        items, _ = await self.repo.get_by_direction(direction, page, page_size)
        return items

    async def get_by_author(
        self, author: str, page: int, page_size: int
    ) -> list[TranslationTafseerDetail]:
        if not author or len(author.strip()) == 0:
            raise HTTPException(status_code=400, detail="Author name required")
        items, _ = await self.repo.get_by_author(author.strip(), page, page_size)
        return items

    async def create(
        self, title: str, lang: str, author: str, direction: str | None, description: str | None
    ) -> TranslationTafseerDetail:
        if not title or not title.strip():
            raise HTTPException(status_code=400, detail="Title is required")
        if not lang or len(lang) != 2:
            raise HTTPException(status_code=400, detail="Language code must be 2 characters")
        if not author or not author.strip():
            raise HTTPException(status_code=400, detail="Author name is required")
        if direction and direction not in ("ltr", "rtl"):
            raise HTTPException(status_code=400, detail="Direction must be 'ltr' or 'rtl'")
        existing = await self.repo.get_by_title(title.strip())
        if existing:
            raise HTTPException(status_code=400, detail="Edition title already exists")
        return await self.repo.create(title.strip(), lang, author.strip(), direction, description)

    async def update(
        self,
        detail_id: int,
        title: str | None,
        lang: str | None,
        author: str | None,
        direction: str | None,
        description: str | None,
    ) -> TranslationTafseerDetail:
        detail = await self.get_by_id(detail_id)
        if title is not None:
            if not title.strip():
                raise HTTPException(status_code=400, detail="Title cannot be empty")
            existing = await self.repo.get_by_title(title.strip())
            if existing and existing.id != detail_id:
                raise HTTPException(status_code=400, detail="Edition title already exists")
        if lang is not None and len(lang) != 2:
            raise HTTPException(status_code=400, detail="Language code must be 2 characters")
        if author is not None and not author.strip():
            raise HTTPException(status_code=400, detail="Author name is required")
        if direction is not None and direction not in ("ltr", "rtl"):
            raise HTTPException(status_code=400, detail="Direction must be 'ltr' or 'rtl'")
        return await self.repo.update(detail, title, lang, author, direction, description)

    async def delete(self, detail_id: int) -> None:
        detail = await self.get_by_id(detail_id)
        if await self.repo.has_verse_texts(detail_id):
            raise HTTPException(
                status_code=400, detail="Delete all verse content for this edition first"
            )
        await self.repo.delete(detail)
