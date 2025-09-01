from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_v1_posts_post_id_response_200 import (
    DeleteV1PostsPostIdResponse200,
)
from ...models.delete_v1_posts_post_id_response_400 import (
    DeleteV1PostsPostIdResponse400,
)
from ...models.delete_v1_posts_post_id_response_401 import (
    DeleteV1PostsPostIdResponse401,
)
from ...models.delete_v1_posts_post_id_response_403 import (
    DeleteV1PostsPostIdResponse403,
)
from ...models.delete_v1_posts_post_id_response_404 import (
    DeleteV1PostsPostIdResponse404,
)
from ...models.delete_v1_posts_post_id_response_422 import (
    DeleteV1PostsPostIdResponse422,
)
from ...models.delete_v1_posts_post_id_response_429 import (
    DeleteV1PostsPostIdResponse429,
)
from ...models.delete_v1_posts_post_id_response_500 import (
    DeleteV1PostsPostIdResponse500,
)
from ...models.delete_v1_posts_post_id_response_502 import (
    DeleteV1PostsPostIdResponse502,
)
from ...models.delete_v1_posts_post_id_response_503 import (
    DeleteV1PostsPostIdResponse503,
)
from ...models.delete_v1_posts_post_id_response_504 import (
    DeleteV1PostsPostIdResponse504,
)
from ...types import Response


def _get_kwargs(
    post_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/posts/{post_id}".format(
            post_id=post_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        DeleteV1PostsPostIdResponse200,
        DeleteV1PostsPostIdResponse400,
        DeleteV1PostsPostIdResponse401,
        DeleteV1PostsPostIdResponse403,
        DeleteV1PostsPostIdResponse404,
        DeleteV1PostsPostIdResponse422,
        DeleteV1PostsPostIdResponse429,
        DeleteV1PostsPostIdResponse500,
        DeleteV1PostsPostIdResponse502,
        DeleteV1PostsPostIdResponse503,
        DeleteV1PostsPostIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = DeleteV1PostsPostIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteV1PostsPostIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteV1PostsPostIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteV1PostsPostIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteV1PostsPostIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = DeleteV1PostsPostIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = DeleteV1PostsPostIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteV1PostsPostIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = DeleteV1PostsPostIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = DeleteV1PostsPostIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = DeleteV1PostsPostIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        DeleteV1PostsPostIdResponse200,
        DeleteV1PostsPostIdResponse400,
        DeleteV1PostsPostIdResponse401,
        DeleteV1PostsPostIdResponse403,
        DeleteV1PostsPostIdResponse404,
        DeleteV1PostsPostIdResponse422,
        DeleteV1PostsPostIdResponse429,
        DeleteV1PostsPostIdResponse500,
        DeleteV1PostsPostIdResponse502,
        DeleteV1PostsPostIdResponse503,
        DeleteV1PostsPostIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1PostsPostIdResponse200,
        DeleteV1PostsPostIdResponse400,
        DeleteV1PostsPostIdResponse401,
        DeleteV1PostsPostIdResponse403,
        DeleteV1PostsPostIdResponse404,
        DeleteV1PostsPostIdResponse422,
        DeleteV1PostsPostIdResponse429,
        DeleteV1PostsPostIdResponse500,
        DeleteV1PostsPostIdResponse502,
        DeleteV1PostsPostIdResponse503,
        DeleteV1PostsPostIdResponse504,
    ]
]:
    """Delete a post

     Delete a post.

    Args:
        post_id (str): The id of the post to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1PostsPostIdResponse200, DeleteV1PostsPostIdResponse400, DeleteV1PostsPostIdResponse401, DeleteV1PostsPostIdResponse403, DeleteV1PostsPostIdResponse404, DeleteV1PostsPostIdResponse422, DeleteV1PostsPostIdResponse429, DeleteV1PostsPostIdResponse500, DeleteV1PostsPostIdResponse502, DeleteV1PostsPostIdResponse503, DeleteV1PostsPostIdResponse504]]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1PostsPostIdResponse200,
        DeleteV1PostsPostIdResponse400,
        DeleteV1PostsPostIdResponse401,
        DeleteV1PostsPostIdResponse403,
        DeleteV1PostsPostIdResponse404,
        DeleteV1PostsPostIdResponse422,
        DeleteV1PostsPostIdResponse429,
        DeleteV1PostsPostIdResponse500,
        DeleteV1PostsPostIdResponse502,
        DeleteV1PostsPostIdResponse503,
        DeleteV1PostsPostIdResponse504,
    ]
]:
    """Delete a post

     Delete a post.

    Args:
        post_id (str): The id of the post to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1PostsPostIdResponse200, DeleteV1PostsPostIdResponse400, DeleteV1PostsPostIdResponse401, DeleteV1PostsPostIdResponse403, DeleteV1PostsPostIdResponse404, DeleteV1PostsPostIdResponse422, DeleteV1PostsPostIdResponse429, DeleteV1PostsPostIdResponse500, DeleteV1PostsPostIdResponse502, DeleteV1PostsPostIdResponse503, DeleteV1PostsPostIdResponse504]
    """

    return sync_detailed(
        post_id=post_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1PostsPostIdResponse200,
        DeleteV1PostsPostIdResponse400,
        DeleteV1PostsPostIdResponse401,
        DeleteV1PostsPostIdResponse403,
        DeleteV1PostsPostIdResponse404,
        DeleteV1PostsPostIdResponse422,
        DeleteV1PostsPostIdResponse429,
        DeleteV1PostsPostIdResponse500,
        DeleteV1PostsPostIdResponse502,
        DeleteV1PostsPostIdResponse503,
        DeleteV1PostsPostIdResponse504,
    ]
]:
    """Delete a post

     Delete a post.

    Args:
        post_id (str): The id of the post to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1PostsPostIdResponse200, DeleteV1PostsPostIdResponse400, DeleteV1PostsPostIdResponse401, DeleteV1PostsPostIdResponse403, DeleteV1PostsPostIdResponse404, DeleteV1PostsPostIdResponse422, DeleteV1PostsPostIdResponse429, DeleteV1PostsPostIdResponse500, DeleteV1PostsPostIdResponse502, DeleteV1PostsPostIdResponse503, DeleteV1PostsPostIdResponse504]]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1PostsPostIdResponse200,
        DeleteV1PostsPostIdResponse400,
        DeleteV1PostsPostIdResponse401,
        DeleteV1PostsPostIdResponse403,
        DeleteV1PostsPostIdResponse404,
        DeleteV1PostsPostIdResponse422,
        DeleteV1PostsPostIdResponse429,
        DeleteV1PostsPostIdResponse500,
        DeleteV1PostsPostIdResponse502,
        DeleteV1PostsPostIdResponse503,
        DeleteV1PostsPostIdResponse504,
    ]
]:
    """Delete a post

     Delete a post.

    Args:
        post_id (str): The id of the post to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1PostsPostIdResponse200, DeleteV1PostsPostIdResponse400, DeleteV1PostsPostIdResponse401, DeleteV1PostsPostIdResponse403, DeleteV1PostsPostIdResponse404, DeleteV1PostsPostIdResponse422, DeleteV1PostsPostIdResponse429, DeleteV1PostsPostIdResponse500, DeleteV1PostsPostIdResponse502, DeleteV1PostsPostIdResponse503, DeleteV1PostsPostIdResponse504]
    """

    return (
        await asyncio_detailed(
            post_id=post_id,
            client=client,
        )
    ).parsed
