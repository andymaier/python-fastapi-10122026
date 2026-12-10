# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from typing import Any, Optional
from openapi_server.models.article_list import ArticleList
from openapi_server.models.patch_article import PatchArticle
from openapi_server.models.problem import Problem
from openapi_server.models.request_article import RequestArticle
from openapi_server.models.response_article import ResponseArticle


class BaseShopApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseShopApi.subclasses = BaseShopApi.subclasses + (cls,)
    async def list_articles(
        self,
    ) -> ArticleList:
        """Alle Artikel werden zurückgegeben"""
        ...


    async def create_article(
        self,
        request_article: Optional[RequestArticle],
    ) -> ResponseArticle:
        """# Der Artikel  Ein **Artikel** wird angelegt.  Dieser besteht aus:   - id   - name   - preis  Bitte beachten, dass bei mein ArtikelRequest Objekt keine id mitgegeben werden muss.  Inline-style:  ![alt text](https://witechpedia.com/wp-content/uploads/2026/04/REST-API-Architecture-Diagram-1024x576.jpg \&quot;Logo Title Text 1\&quot;) """
        ...


    async def get_article(
        self,
        id: str,
    ) -> ResponseArticle:
        """Ein spezifischer Artikel wird zurückgegeben"""
        ...


    async def replace_article(
        self,
        id: str,
        request_article: Optional[RequestArticle],
    ) -> ResponseArticle:
        """Ein spezifischer Artikel wird geändert."""
        ...


    async def delete_article(
        self,
        id: str,
    ) -> None:
        """Ein Artikel wird gelöscht"""
        ...


    async def update_article(
        self,
        id: str,
        patch_article: Optional[PatchArticle],
    ) -> ResponseArticle:
        """Mindestens ein Wert im Artikel wird geändert."""
        ...
