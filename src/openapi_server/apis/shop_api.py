# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.shop_api_base import BaseShopApi
import openapi_server.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from typing import Any, Optional
from openapi_server.models.article_list import ArticleList
from openapi_server.models.patch_article import PatchArticle
from openapi_server.models.problem import Problem
from openapi_server.models.request_article import RequestArticle
from openapi_server.models.response_article import ResponseArticle

router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/articles",
    responses={
        200: {"model": ArticleList, "description": "OK"},
        "default": {"model": Problem, "description": "Unerwarteter Fehler"},
    },
    tags=["Shop"],
    summary="Gebe alle Artikel zurück",
    response_model_by_alias=True,
)
async def list_articles(
) -> ArticleList:
    """Alle Artikel werden zurückgegeben"""
    if not BaseShopApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseShopApi.subclasses[0]().list_articles()


@router.post(
    "/articles",
    responses={
        201: {"model": ResponseArticle, "description": "Created"},
        400: {"model": Problem, "description": "Ungültige Anfrage"},
        500: {"model": Problem, "description": "Interner Serverfehler"},
        "default": {"model": Problem, "description": "Unerwarteter Fehler"},
    },
    tags=["Shop"],
    summary="Lege einen Artikel",
    response_model_by_alias=True,
)
async def create_article(
    request_article: Optional[RequestArticle] = Body(None, description=""),
) -> ResponseArticle:
    """# Der Artikel  Ein **Artikel** wird angelegt.  Dieser besteht aus:   - id   - name   - preis  Bitte beachten, dass bei mein ArtikelRequest Objekt keine id mitgegeben werden muss.  Inline-style:  ![alt text](https://witechpedia.com/wp-content/uploads/2026/04/REST-API-Architecture-Diagram-1024x576.jpg \&quot;Logo Title Text 1\&quot;) """
    if not BaseShopApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseShopApi.subclasses[0]().create_article(request_article)


@router.get(
    "/articles/{id}",
    responses={
        200: {"model": ResponseArticle, "description": "OK"},
        "default": {"model": Problem, "description": "Unerwarteter Fehler"},
    },
    tags=["Shop"],
    summary="Gebe einen spezifischen Artikel zurück",
    response_model_by_alias=True,
)
async def get_article(
    id: str = Path(..., description=""),
) -> ResponseArticle:
    """Ein spezifischer Artikel wird zurückgegeben"""
    if not BaseShopApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseShopApi.subclasses[0]().get_article(id)


@router.put(
    "/articles/{id}",
    responses={
        200: {"model": ResponseArticle, "description": "Change"},
        "default": {"model": Problem, "description": "Unerwarteter Fehler"},
    },
    tags=["Shop"],
    summary="Ändere einen spezifischen Artikel",
    response_model_by_alias=True,
)
async def replace_article(
    id: str = Path(..., description=""),
    request_article: Optional[RequestArticle] = Body(None, description=""),
) -> ResponseArticle:
    """Ein spezifischer Artikel wird geändert."""
    if not BaseShopApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseShopApi.subclasses[0]().replace_article(id, request_article)


@router.delete(
    "/articles/{id}",
    responses={
        200: {"description": "Delete"},
        "default": {"model": Problem, "description": "Unerwarteter Fehler"},
    },
    tags=["Shop"],
    summary="Lösche den Artikel",
    response_model_by_alias=True,
)
async def delete_article(
    id: str = Path(..., description=""),
) -> None:
    """Ein Artikel wird gelöscht"""
    if not BaseShopApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseShopApi.subclasses[0]().delete_article(id)


@router.patch(
    "/articles/{id}",
    responses={
        200: {"model": ResponseArticle, "description": "Change"},
        "default": {"model": Problem, "description": "Unerwarteter Fehler"},
    },
    tags=["Shop"],
    summary="Ändere mindestens einen Wert im Artikel",
    response_model_by_alias=True,
)
async def update_article(
    id: str = Path(..., description=""),
    patch_article: Optional[PatchArticle] = Body(None, description=""),
) -> ResponseArticle:
    """Mindestens ein Wert im Artikel wird geändert."""
    if not BaseShopApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseShopApi.subclasses[0]().update_article(id, patch_article)
