from fastapi import APIRouter, Depends, Query, Path, status
from mawaqit.schemas.detail import (
    TranslationTafseerDetailResponse,
    TranslationTafseerDetailSimple,
    TranslationTafseerDetailList,
    TranslationTafseerDetailCreate,
    TranslationTafseerDetailUpdate,
)
from mawaqit.services.detail import TranslationTafseerDetailService
from mawaqit.api.deps import get_translation_tafseer_details_service, get_current_admin_any

router = APIRouter(prefix="/translation-tafseer-details", tags=["Translation/Tafseer Details"])


@router.get("", response_model=TranslationTafseerDetailList)
async def list_details(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    lang: str | None = Query(None, min_length=2, max_length=2),
    direction: str | None = Query(None, pattern="^(ltr|rtl)$"),
    author: str | None = Query(None, max_length=100),
    search: str | None = Query(None, max_length=200),
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
):
    items, total = await service.get_all(page, page_size, lang, direction, author, search)
    total_pages = (total + page_size - 1) // page_size
    return TranslationTafseerDetailList(
        items=items, total=total, page=page, page_size=page_size, total_pages=total_pages
    )


@router.get("/all", response_model=list[TranslationTafseerDetailSimple])
async def list_all_simple(
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
):
    return await service.get_all_simple()


@router.get("/{id}", response_model=TranslationTafseerDetailResponse)
async def get_detail(
    id: int,
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
):
    return await service.get_by_id(id)


@router.get("/by-lang/{lang}", response_model=list[TranslationTafseerDetailResponse])
async def get_by_lang(
    lang: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(100, ge=1, le=100),
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
):
    return await service.get_by_lang(lang, page, page_size)


@router.get("/by-direction/{direction}", response_model=list[TranslationTafseerDetailResponse])
async def get_by_direction(
    direction: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(100, ge=1, le=100),
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
):
    return await service.get_by_direction(direction, page, page_size)


@router.get("/by-author/{author}", response_model=list[TranslationTafseerDetailResponse])
async def get_by_author(
    author: str = Path(...),
    page: int = Query(1, ge=1),
    page_size: int = Query(100, ge=1, le=100),
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
):
    return await service.get_by_author(author, page, page_size)


@router.post(
    "", response_model=TranslationTafseerDetailResponse, status_code=status.HTTP_201_CREATED
)
async def create_detail(
    data: TranslationTafseerDetailCreate,
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
    _=Depends(get_current_admin_any),
):
    return await service.create(data.title, data.lang, data.author, data.direction, data.description)


@router.patch("/{id}", response_model=TranslationTafseerDetailResponse)
async def update_detail(
    id: int,
    data: TranslationTafseerDetailUpdate,
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
    _=Depends(get_current_admin_any),
):
    return await service.update(id, data.title, data.lang, data.author, data.direction, data.description)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_detail(
    id: int,
    service: TranslationTafseerDetailService = Depends(get_translation_tafseer_details_service),
    _=Depends(get_current_admin_any),
):
    await service.delete(id)
