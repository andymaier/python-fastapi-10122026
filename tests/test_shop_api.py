# coding: utf-8

from fastapi.testclient import TestClient


from typing import Any, Optional  # noqa: F401
from openapi_server.models.article_list import ArticleList  # noqa: F401
from openapi_server.models.patch_article import PatchArticle  # noqa: F401
from openapi_server.models.problem import Problem  # noqa: F401
from openapi_server.models.request_article import RequestArticle  # noqa: F401
from openapi_server.models.response_article import ResponseArticle  # noqa: F401


def test_list_articles(client: TestClient):
    """Test case for list_articles

    Gebe alle Artikel zurück
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/articles",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_create_article(client: TestClient):
    """Test case for create_article

    Lege einen Artikel
    """
    request_article = openapi_server.RequestArticle()

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/articles",
    #    headers=headers,
    #    json=request_article,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_get_article(client: TestClient):
    """Test case for get_article

    Gebe einen spezifischen Artikel zurück
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/articles/{id}".format(id='id_example'),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_replace_article(client: TestClient):
    """Test case for replace_article

    Ändere einen spezifischen Artikel
    """
    request_article = openapi_server.RequestArticle()

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "PUT",
    #    "/articles/{id}".format(id='id_example'),
    #    headers=headers,
    #    json=request_article,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_delete_article(client: TestClient):
    """Test case for delete_article

    Lösche den Artikel
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "DELETE",
    #    "/articles/{id}".format(id='id_example'),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_update_article(client: TestClient):
    """Test case for update_article

    Ändere mindestens einen Wert im Artikel
    """
    patch_article = openapi_server.PatchArticle()

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "PATCH",
    #    "/articles/{id}".format(id='id_example'),
    #    headers=headers,
    #    json=patch_article,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

