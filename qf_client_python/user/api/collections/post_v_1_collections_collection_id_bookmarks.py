from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_collections_collection_id_bookmarks_ayah import (
    PostV1CollectionsCollectionIdBookmarksAyah,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_200 import (
    PostV1CollectionsCollectionIdBookmarksResponse200,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_400 import (
    PostV1CollectionsCollectionIdBookmarksResponse400,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_401 import (
    PostV1CollectionsCollectionIdBookmarksResponse401,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_403 import (
    PostV1CollectionsCollectionIdBookmarksResponse403,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_404 import (
    PostV1CollectionsCollectionIdBookmarksResponse404,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_422 import (
    PostV1CollectionsCollectionIdBookmarksResponse422,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_429 import (
    PostV1CollectionsCollectionIdBookmarksResponse429,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_500 import (
    PostV1CollectionsCollectionIdBookmarksResponse500,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_502 import (
    PostV1CollectionsCollectionIdBookmarksResponse502,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_503 import (
    PostV1CollectionsCollectionIdBookmarksResponse503,
)
from ...models.post_v1_collections_collection_id_bookmarks_response_504 import (
    PostV1CollectionsCollectionIdBookmarksResponse504,
)
from ...models.post_v1_collections_collection_id_bookmarks_surah_juz_or_page import (
    PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage,
)
from ...types import Response


def _get_kwargs(
    collection_id: str,
    *,
    body: Union[
        "PostV1CollectionsCollectionIdBookmarksAyah",
        "PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage",
    ],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/collections/{collection_id}/bookmarks".format(
            collection_id=collection_id,
        ),
    }

    _kwargs["json"]: dict[str, Any]
    if isinstance(body, PostV1CollectionsCollectionIdBookmarksAyah):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1CollectionsCollectionIdBookmarksResponse200,
        PostV1CollectionsCollectionIdBookmarksResponse400,
        PostV1CollectionsCollectionIdBookmarksResponse401,
        PostV1CollectionsCollectionIdBookmarksResponse403,
        PostV1CollectionsCollectionIdBookmarksResponse404,
        PostV1CollectionsCollectionIdBookmarksResponse422,
        PostV1CollectionsCollectionIdBookmarksResponse429,
        PostV1CollectionsCollectionIdBookmarksResponse500,
        PostV1CollectionsCollectionIdBookmarksResponse502,
        PostV1CollectionsCollectionIdBookmarksResponse503,
        PostV1CollectionsCollectionIdBookmarksResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1CollectionsCollectionIdBookmarksResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = PostV1CollectionsCollectionIdBookmarksResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = PostV1CollectionsCollectionIdBookmarksResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = PostV1CollectionsCollectionIdBookmarksResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = PostV1CollectionsCollectionIdBookmarksResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = PostV1CollectionsCollectionIdBookmarksResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = PostV1CollectionsCollectionIdBookmarksResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = PostV1CollectionsCollectionIdBookmarksResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = PostV1CollectionsCollectionIdBookmarksResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = PostV1CollectionsCollectionIdBookmarksResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = PostV1CollectionsCollectionIdBookmarksResponse504.from_dict(
            response.json()
        )

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1CollectionsCollectionIdBookmarksResponse200,
        PostV1CollectionsCollectionIdBookmarksResponse400,
        PostV1CollectionsCollectionIdBookmarksResponse401,
        PostV1CollectionsCollectionIdBookmarksResponse403,
        PostV1CollectionsCollectionIdBookmarksResponse404,
        PostV1CollectionsCollectionIdBookmarksResponse422,
        PostV1CollectionsCollectionIdBookmarksResponse429,
        PostV1CollectionsCollectionIdBookmarksResponse500,
        PostV1CollectionsCollectionIdBookmarksResponse502,
        PostV1CollectionsCollectionIdBookmarksResponse503,
        PostV1CollectionsCollectionIdBookmarksResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        "PostV1CollectionsCollectionIdBookmarksAyah",
        "PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage",
    ],
) -> Response[
    Union[
        PostV1CollectionsCollectionIdBookmarksResponse200,
        PostV1CollectionsCollectionIdBookmarksResponse400,
        PostV1CollectionsCollectionIdBookmarksResponse401,
        PostV1CollectionsCollectionIdBookmarksResponse403,
        PostV1CollectionsCollectionIdBookmarksResponse404,
        PostV1CollectionsCollectionIdBookmarksResponse422,
        PostV1CollectionsCollectionIdBookmarksResponse429,
        PostV1CollectionsCollectionIdBookmarksResponse500,
        PostV1CollectionsCollectionIdBookmarksResponse502,
        PostV1CollectionsCollectionIdBookmarksResponse503,
        PostV1CollectionsCollectionIdBookmarksResponse504,
    ]
]:
    """Add collection Bookmark

     Add a bookmark to an existing collection.

    Args:
        collection_id (str): The Id of the collection to be added. Example:
            cmeswvei10008d294atxfhryv.
        body (Union['PostV1CollectionsCollectionIdBookmarksAyah',
            'PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1CollectionsCollectionIdBookmarksResponse200, PostV1CollectionsCollectionIdBookmarksResponse400, PostV1CollectionsCollectionIdBookmarksResponse401, PostV1CollectionsCollectionIdBookmarksResponse403, PostV1CollectionsCollectionIdBookmarksResponse404, PostV1CollectionsCollectionIdBookmarksResponse422, PostV1CollectionsCollectionIdBookmarksResponse429, PostV1CollectionsCollectionIdBookmarksResponse500, PostV1CollectionsCollectionIdBookmarksResponse502, PostV1CollectionsCollectionIdBookmarksResponse503, PostV1CollectionsCollectionIdBookmarksResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        "PostV1CollectionsCollectionIdBookmarksAyah",
        "PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage",
    ],
) -> Optional[
    Union[
        PostV1CollectionsCollectionIdBookmarksResponse200,
        PostV1CollectionsCollectionIdBookmarksResponse400,
        PostV1CollectionsCollectionIdBookmarksResponse401,
        PostV1CollectionsCollectionIdBookmarksResponse403,
        PostV1CollectionsCollectionIdBookmarksResponse404,
        PostV1CollectionsCollectionIdBookmarksResponse422,
        PostV1CollectionsCollectionIdBookmarksResponse429,
        PostV1CollectionsCollectionIdBookmarksResponse500,
        PostV1CollectionsCollectionIdBookmarksResponse502,
        PostV1CollectionsCollectionIdBookmarksResponse503,
        PostV1CollectionsCollectionIdBookmarksResponse504,
    ]
]:
    """Add collection Bookmark

     Add a bookmark to an existing collection.

    Args:
        collection_id (str): The Id of the collection to be added. Example:
            cmeswvei10008d294atxfhryv.
        body (Union['PostV1CollectionsCollectionIdBookmarksAyah',
            'PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1CollectionsCollectionIdBookmarksResponse200, PostV1CollectionsCollectionIdBookmarksResponse400, PostV1CollectionsCollectionIdBookmarksResponse401, PostV1CollectionsCollectionIdBookmarksResponse403, PostV1CollectionsCollectionIdBookmarksResponse404, PostV1CollectionsCollectionIdBookmarksResponse422, PostV1CollectionsCollectionIdBookmarksResponse429, PostV1CollectionsCollectionIdBookmarksResponse500, PostV1CollectionsCollectionIdBookmarksResponse502, PostV1CollectionsCollectionIdBookmarksResponse503, PostV1CollectionsCollectionIdBookmarksResponse504]
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        "PostV1CollectionsCollectionIdBookmarksAyah",
        "PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage",
    ],
) -> Response[
    Union[
        PostV1CollectionsCollectionIdBookmarksResponse200,
        PostV1CollectionsCollectionIdBookmarksResponse400,
        PostV1CollectionsCollectionIdBookmarksResponse401,
        PostV1CollectionsCollectionIdBookmarksResponse403,
        PostV1CollectionsCollectionIdBookmarksResponse404,
        PostV1CollectionsCollectionIdBookmarksResponse422,
        PostV1CollectionsCollectionIdBookmarksResponse429,
        PostV1CollectionsCollectionIdBookmarksResponse500,
        PostV1CollectionsCollectionIdBookmarksResponse502,
        PostV1CollectionsCollectionIdBookmarksResponse503,
        PostV1CollectionsCollectionIdBookmarksResponse504,
    ]
]:
    """Add collection Bookmark

     Add a bookmark to an existing collection.

    Args:
        collection_id (str): The Id of the collection to be added. Example:
            cmeswvei10008d294atxfhryv.
        body (Union['PostV1CollectionsCollectionIdBookmarksAyah',
            'PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1CollectionsCollectionIdBookmarksResponse200, PostV1CollectionsCollectionIdBookmarksResponse400, PostV1CollectionsCollectionIdBookmarksResponse401, PostV1CollectionsCollectionIdBookmarksResponse403, PostV1CollectionsCollectionIdBookmarksResponse404, PostV1CollectionsCollectionIdBookmarksResponse422, PostV1CollectionsCollectionIdBookmarksResponse429, PostV1CollectionsCollectionIdBookmarksResponse500, PostV1CollectionsCollectionIdBookmarksResponse502, PostV1CollectionsCollectionIdBookmarksResponse503, PostV1CollectionsCollectionIdBookmarksResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        "PostV1CollectionsCollectionIdBookmarksAyah",
        "PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage",
    ],
) -> Optional[
    Union[
        PostV1CollectionsCollectionIdBookmarksResponse200,
        PostV1CollectionsCollectionIdBookmarksResponse400,
        PostV1CollectionsCollectionIdBookmarksResponse401,
        PostV1CollectionsCollectionIdBookmarksResponse403,
        PostV1CollectionsCollectionIdBookmarksResponse404,
        PostV1CollectionsCollectionIdBookmarksResponse422,
        PostV1CollectionsCollectionIdBookmarksResponse429,
        PostV1CollectionsCollectionIdBookmarksResponse500,
        PostV1CollectionsCollectionIdBookmarksResponse502,
        PostV1CollectionsCollectionIdBookmarksResponse503,
        PostV1CollectionsCollectionIdBookmarksResponse504,
    ]
]:
    """Add collection Bookmark

     Add a bookmark to an existing collection.

    Args:
        collection_id (str): The Id of the collection to be added. Example:
            cmeswvei10008d294atxfhryv.
        body (Union['PostV1CollectionsCollectionIdBookmarksAyah',
            'PostV1CollectionsCollectionIdBookmarksSurahJuzOrPage']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1CollectionsCollectionIdBookmarksResponse200, PostV1CollectionsCollectionIdBookmarksResponse400, PostV1CollectionsCollectionIdBookmarksResponse401, PostV1CollectionsCollectionIdBookmarksResponse403, PostV1CollectionsCollectionIdBookmarksResponse404, PostV1CollectionsCollectionIdBookmarksResponse422, PostV1CollectionsCollectionIdBookmarksResponse429, PostV1CollectionsCollectionIdBookmarksResponse500, PostV1CollectionsCollectionIdBookmarksResponse502, PostV1CollectionsCollectionIdBookmarksResponse503, PostV1CollectionsCollectionIdBookmarksResponse504]
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            body=body,
        )
    ).parsed
