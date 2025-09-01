from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_200 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_400 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_401 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_403 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_404 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_422 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_429 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_500 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_502 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_503 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
)
from ...models.delete_v1_collections_collection_id_bookmarks_bookmark_id_response_504 import (
    DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
)
from ...types import Response


def _get_kwargs(
    collection_id: str,
    bookmark_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/collections/{collection_id}/bookmarks/{bookmark_id}".format(
            collection_id=collection_id,
            bookmark_id=bookmark_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200.from_dict(
                response.json()
            )
        )

        return response_200

    if response.status_code == 400:
        response_400 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400.from_dict(
                response.json()
            )
        )

        return response_400

    if response.status_code == 401:
        response_401 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401.from_dict(
                response.json()
            )
        )

        return response_401

    if response.status_code == 403:
        response_403 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403.from_dict(
                response.json()
            )
        )

        return response_403

    if response.status_code == 404:
        response_404 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404.from_dict(
                response.json()
            )
        )

        return response_404

    if response.status_code == 422:
        response_422 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422.from_dict(
                response.json()
            )
        )

        return response_422

    if response.status_code == 429:
        response_429 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429.from_dict(
                response.json()
            )
        )

        return response_429

    if response.status_code == 500:
        response_500 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500.from_dict(
                response.json()
            )
        )

        return response_500

    if response.status_code == 502:
        response_502 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502.from_dict(
                response.json()
            )
        )

        return response_502

    if response.status_code == 503:
        response_503 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503.from_dict(
                response.json()
            )
        )

        return response_503

    if response.status_code == 504:
        response_504 = (
            DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504.from_dict(
                response.json()
            )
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
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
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
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
    ]
]:
    """Delete collection bookmark by id

     Delete a bookmark from an existing collection by bookmark's id. When successfully deleted, the
    bookmark itself does not get deleted but rather only detached from the collection.

    Args:
        collection_id (str): The Id of the collection to be deleted. Example:
            cmeswveis000ad294fobr1pgm.
        bookmark_id (str): The Id of the bookmark to be deleted. Example:
            cmeswveis000bd29490udbmsq.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        bookmark_id=bookmark_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
    ]
]:
    """Delete collection bookmark by id

     Delete a bookmark from an existing collection by bookmark's id. When successfully deleted, the
    bookmark itself does not get deleted but rather only detached from the collection.

    Args:
        collection_id (str): The Id of the collection to be deleted. Example:
            cmeswveis000ad294fobr1pgm.
        bookmark_id (str): The Id of the bookmark to be deleted. Example:
            cmeswveis000bd29490udbmsq.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504]
    """

    return sync_detailed(
        collection_id=collection_id,
        bookmark_id=bookmark_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
    ]
]:
    """Delete collection bookmark by id

     Delete a bookmark from an existing collection by bookmark's id. When successfully deleted, the
    bookmark itself does not get deleted but rather only detached from the collection.

    Args:
        collection_id (str): The Id of the collection to be deleted. Example:
            cmeswveis000ad294fobr1pgm.
        bookmark_id (str): The Id of the bookmark to be deleted. Example:
            cmeswveis000bd29490udbmsq.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        bookmark_id=bookmark_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503,
        DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504,
    ]
]:
    """Delete collection bookmark by id

     Delete a bookmark from an existing collection by bookmark's id. When successfully deleted, the
    bookmark itself does not get deleted but rather only detached from the collection.

    Args:
        collection_id (str): The Id of the collection to be deleted. Example:
            cmeswveis000ad294fobr1pgm.
        bookmark_id (str): The Id of the bookmark to be deleted. Example:
            cmeswveis000bd29490udbmsq.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse200, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse400, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse401, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse403, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse404, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse422, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse429, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse500, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse502, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse503, DeleteV1CollectionsCollectionIdBookmarksBookmarkIdResponse504]
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            bookmark_id=bookmark_id,
            client=client,
        )
    ).parsed
