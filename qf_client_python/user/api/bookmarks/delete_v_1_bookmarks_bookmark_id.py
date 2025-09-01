from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_v1_bookmarks_bookmark_id_response_200 import (
    DeleteV1BookmarksBookmarkIdResponse200,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_400 import (
    DeleteV1BookmarksBookmarkIdResponse400,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_401 import (
    DeleteV1BookmarksBookmarkIdResponse401,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_403 import (
    DeleteV1BookmarksBookmarkIdResponse403,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_404 import (
    DeleteV1BookmarksBookmarkIdResponse404,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_422 import (
    DeleteV1BookmarksBookmarkIdResponse422,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_429 import (
    DeleteV1BookmarksBookmarkIdResponse429,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_500 import (
    DeleteV1BookmarksBookmarkIdResponse500,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_502 import (
    DeleteV1BookmarksBookmarkIdResponse502,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_503 import (
    DeleteV1BookmarksBookmarkIdResponse503,
)
from ...models.delete_v1_bookmarks_bookmark_id_response_504 import (
    DeleteV1BookmarksBookmarkIdResponse504,
)
from ...types import Response


def _get_kwargs(
    bookmark_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/bookmarks/{bookmark_id}".format(
            bookmark_id=bookmark_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        DeleteV1BookmarksBookmarkIdResponse200,
        DeleteV1BookmarksBookmarkIdResponse400,
        DeleteV1BookmarksBookmarkIdResponse401,
        DeleteV1BookmarksBookmarkIdResponse403,
        DeleteV1BookmarksBookmarkIdResponse404,
        DeleteV1BookmarksBookmarkIdResponse422,
        DeleteV1BookmarksBookmarkIdResponse429,
        DeleteV1BookmarksBookmarkIdResponse500,
        DeleteV1BookmarksBookmarkIdResponse502,
        DeleteV1BookmarksBookmarkIdResponse503,
        DeleteV1BookmarksBookmarkIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = DeleteV1BookmarksBookmarkIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteV1BookmarksBookmarkIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteV1BookmarksBookmarkIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteV1BookmarksBookmarkIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteV1BookmarksBookmarkIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = DeleteV1BookmarksBookmarkIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = DeleteV1BookmarksBookmarkIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteV1BookmarksBookmarkIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = DeleteV1BookmarksBookmarkIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = DeleteV1BookmarksBookmarkIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = DeleteV1BookmarksBookmarkIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        DeleteV1BookmarksBookmarkIdResponse200,
        DeleteV1BookmarksBookmarkIdResponse400,
        DeleteV1BookmarksBookmarkIdResponse401,
        DeleteV1BookmarksBookmarkIdResponse403,
        DeleteV1BookmarksBookmarkIdResponse404,
        DeleteV1BookmarksBookmarkIdResponse422,
        DeleteV1BookmarksBookmarkIdResponse429,
        DeleteV1BookmarksBookmarkIdResponse500,
        DeleteV1BookmarksBookmarkIdResponse502,
        DeleteV1BookmarksBookmarkIdResponse503,
        DeleteV1BookmarksBookmarkIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1BookmarksBookmarkIdResponse200,
        DeleteV1BookmarksBookmarkIdResponse400,
        DeleteV1BookmarksBookmarkIdResponse401,
        DeleteV1BookmarksBookmarkIdResponse403,
        DeleteV1BookmarksBookmarkIdResponse404,
        DeleteV1BookmarksBookmarkIdResponse422,
        DeleteV1BookmarksBookmarkIdResponse429,
        DeleteV1BookmarksBookmarkIdResponse500,
        DeleteV1BookmarksBookmarkIdResponse502,
        DeleteV1BookmarksBookmarkIdResponse503,
        DeleteV1BookmarksBookmarkIdResponse504,
    ]
]:
    """Delete Bookmark

     Delete a bookmark by id.

    Args:
        bookmark_id (str): The id of the bookmark to be deleted. Example:
            cmeswve9m0006d2941eho5c80.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1BookmarksBookmarkIdResponse200, DeleteV1BookmarksBookmarkIdResponse400, DeleteV1BookmarksBookmarkIdResponse401, DeleteV1BookmarksBookmarkIdResponse403, DeleteV1BookmarksBookmarkIdResponse404, DeleteV1BookmarksBookmarkIdResponse422, DeleteV1BookmarksBookmarkIdResponse429, DeleteV1BookmarksBookmarkIdResponse500, DeleteV1BookmarksBookmarkIdResponse502, DeleteV1BookmarksBookmarkIdResponse503, DeleteV1BookmarksBookmarkIdResponse504]]
    """

    kwargs = _get_kwargs(
        bookmark_id=bookmark_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1BookmarksBookmarkIdResponse200,
        DeleteV1BookmarksBookmarkIdResponse400,
        DeleteV1BookmarksBookmarkIdResponse401,
        DeleteV1BookmarksBookmarkIdResponse403,
        DeleteV1BookmarksBookmarkIdResponse404,
        DeleteV1BookmarksBookmarkIdResponse422,
        DeleteV1BookmarksBookmarkIdResponse429,
        DeleteV1BookmarksBookmarkIdResponse500,
        DeleteV1BookmarksBookmarkIdResponse502,
        DeleteV1BookmarksBookmarkIdResponse503,
        DeleteV1BookmarksBookmarkIdResponse504,
    ]
]:
    """Delete Bookmark

     Delete a bookmark by id.

    Args:
        bookmark_id (str): The id of the bookmark to be deleted. Example:
            cmeswve9m0006d2941eho5c80.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1BookmarksBookmarkIdResponse200, DeleteV1BookmarksBookmarkIdResponse400, DeleteV1BookmarksBookmarkIdResponse401, DeleteV1BookmarksBookmarkIdResponse403, DeleteV1BookmarksBookmarkIdResponse404, DeleteV1BookmarksBookmarkIdResponse422, DeleteV1BookmarksBookmarkIdResponse429, DeleteV1BookmarksBookmarkIdResponse500, DeleteV1BookmarksBookmarkIdResponse502, DeleteV1BookmarksBookmarkIdResponse503, DeleteV1BookmarksBookmarkIdResponse504]
    """

    return sync_detailed(
        bookmark_id=bookmark_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1BookmarksBookmarkIdResponse200,
        DeleteV1BookmarksBookmarkIdResponse400,
        DeleteV1BookmarksBookmarkIdResponse401,
        DeleteV1BookmarksBookmarkIdResponse403,
        DeleteV1BookmarksBookmarkIdResponse404,
        DeleteV1BookmarksBookmarkIdResponse422,
        DeleteV1BookmarksBookmarkIdResponse429,
        DeleteV1BookmarksBookmarkIdResponse500,
        DeleteV1BookmarksBookmarkIdResponse502,
        DeleteV1BookmarksBookmarkIdResponse503,
        DeleteV1BookmarksBookmarkIdResponse504,
    ]
]:
    """Delete Bookmark

     Delete a bookmark by id.

    Args:
        bookmark_id (str): The id of the bookmark to be deleted. Example:
            cmeswve9m0006d2941eho5c80.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1BookmarksBookmarkIdResponse200, DeleteV1BookmarksBookmarkIdResponse400, DeleteV1BookmarksBookmarkIdResponse401, DeleteV1BookmarksBookmarkIdResponse403, DeleteV1BookmarksBookmarkIdResponse404, DeleteV1BookmarksBookmarkIdResponse422, DeleteV1BookmarksBookmarkIdResponse429, DeleteV1BookmarksBookmarkIdResponse500, DeleteV1BookmarksBookmarkIdResponse502, DeleteV1BookmarksBookmarkIdResponse503, DeleteV1BookmarksBookmarkIdResponse504]]
    """

    kwargs = _get_kwargs(
        bookmark_id=bookmark_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    bookmark_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1BookmarksBookmarkIdResponse200,
        DeleteV1BookmarksBookmarkIdResponse400,
        DeleteV1BookmarksBookmarkIdResponse401,
        DeleteV1BookmarksBookmarkIdResponse403,
        DeleteV1BookmarksBookmarkIdResponse404,
        DeleteV1BookmarksBookmarkIdResponse422,
        DeleteV1BookmarksBookmarkIdResponse429,
        DeleteV1BookmarksBookmarkIdResponse500,
        DeleteV1BookmarksBookmarkIdResponse502,
        DeleteV1BookmarksBookmarkIdResponse503,
        DeleteV1BookmarksBookmarkIdResponse504,
    ]
]:
    """Delete Bookmark

     Delete a bookmark by id.

    Args:
        bookmark_id (str): The id of the bookmark to be deleted. Example:
            cmeswve9m0006d2941eho5c80.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1BookmarksBookmarkIdResponse200, DeleteV1BookmarksBookmarkIdResponse400, DeleteV1BookmarksBookmarkIdResponse401, DeleteV1BookmarksBookmarkIdResponse403, DeleteV1BookmarksBookmarkIdResponse404, DeleteV1BookmarksBookmarkIdResponse422, DeleteV1BookmarksBookmarkIdResponse429, DeleteV1BookmarksBookmarkIdResponse500, DeleteV1BookmarksBookmarkIdResponse502, DeleteV1BookmarksBookmarkIdResponse503, DeleteV1BookmarksBookmarkIdResponse504]
    """

    return (
        await asyncio_detailed(
            bookmark_id=bookmark_id,
            client=client,
        )
    ).parsed
