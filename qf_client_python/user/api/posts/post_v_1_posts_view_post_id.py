from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_posts_view_post_id_body import PostV1PostsViewPostIdBody
from ...models.post_v1_posts_view_post_id_response_200 import (
    PostV1PostsViewPostIdResponse200,
)
from ...models.post_v1_posts_view_post_id_response_400 import (
    PostV1PostsViewPostIdResponse400,
)
from ...models.post_v1_posts_view_post_id_response_401 import (
    PostV1PostsViewPostIdResponse401,
)
from ...models.post_v1_posts_view_post_id_response_403 import (
    PostV1PostsViewPostIdResponse403,
)
from ...models.post_v1_posts_view_post_id_response_404 import (
    PostV1PostsViewPostIdResponse404,
)
from ...models.post_v1_posts_view_post_id_response_422 import (
    PostV1PostsViewPostIdResponse422,
)
from ...models.post_v1_posts_view_post_id_response_429 import (
    PostV1PostsViewPostIdResponse429,
)
from ...models.post_v1_posts_view_post_id_response_500 import (
    PostV1PostsViewPostIdResponse500,
)
from ...models.post_v1_posts_view_post_id_response_502 import (
    PostV1PostsViewPostIdResponse502,
)
from ...models.post_v1_posts_view_post_id_response_503 import (
    PostV1PostsViewPostIdResponse503,
)
from ...models.post_v1_posts_view_post_id_response_504 import (
    PostV1PostsViewPostIdResponse504,
)
from ...types import Response


def _get_kwargs(
    post_id: str,
    *,
    body: PostV1PostsViewPostIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/posts/view/{post_id}".format(
            post_id=post_id,
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1PostsViewPostIdResponse200,
        PostV1PostsViewPostIdResponse400,
        PostV1PostsViewPostIdResponse401,
        PostV1PostsViewPostIdResponse403,
        PostV1PostsViewPostIdResponse404,
        PostV1PostsViewPostIdResponse422,
        PostV1PostsViewPostIdResponse429,
        PostV1PostsViewPostIdResponse500,
        PostV1PostsViewPostIdResponse502,
        PostV1PostsViewPostIdResponse503,
        PostV1PostsViewPostIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1PostsViewPostIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1PostsViewPostIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1PostsViewPostIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1PostsViewPostIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1PostsViewPostIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1PostsViewPostIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1PostsViewPostIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1PostsViewPostIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1PostsViewPostIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1PostsViewPostIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1PostsViewPostIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1PostsViewPostIdResponse200,
        PostV1PostsViewPostIdResponse400,
        PostV1PostsViewPostIdResponse401,
        PostV1PostsViewPostIdResponse403,
        PostV1PostsViewPostIdResponse404,
        PostV1PostsViewPostIdResponse422,
        PostV1PostsViewPostIdResponse429,
        PostV1PostsViewPostIdResponse500,
        PostV1PostsViewPostIdResponse502,
        PostV1PostsViewPostIdResponse503,
        PostV1PostsViewPostIdResponse504,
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
    body: PostV1PostsViewPostIdBody,
) -> Response[
    Union[
        PostV1PostsViewPostIdResponse200,
        PostV1PostsViewPostIdResponse400,
        PostV1PostsViewPostIdResponse401,
        PostV1PostsViewPostIdResponse403,
        PostV1PostsViewPostIdResponse404,
        PostV1PostsViewPostIdResponse422,
        PostV1PostsViewPostIdResponse429,
        PostV1PostsViewPostIdResponse500,
        PostV1PostsViewPostIdResponse502,
        PostV1PostsViewPostIdResponse503,
        PostV1PostsViewPostIdResponse504,
    ]
]:
    """Log a post view

     Log a post view.

    Args:
        post_id (str): The id of the post. Example: 1234.
        body (PostV1PostsViewPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1PostsViewPostIdResponse200, PostV1PostsViewPostIdResponse400, PostV1PostsViewPostIdResponse401, PostV1PostsViewPostIdResponse403, PostV1PostsViewPostIdResponse404, PostV1PostsViewPostIdResponse422, PostV1PostsViewPostIdResponse429, PostV1PostsViewPostIdResponse500, PostV1PostsViewPostIdResponse502, PostV1PostsViewPostIdResponse503, PostV1PostsViewPostIdResponse504]]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1PostsViewPostIdBody,
) -> Optional[
    Union[
        PostV1PostsViewPostIdResponse200,
        PostV1PostsViewPostIdResponse400,
        PostV1PostsViewPostIdResponse401,
        PostV1PostsViewPostIdResponse403,
        PostV1PostsViewPostIdResponse404,
        PostV1PostsViewPostIdResponse422,
        PostV1PostsViewPostIdResponse429,
        PostV1PostsViewPostIdResponse500,
        PostV1PostsViewPostIdResponse502,
        PostV1PostsViewPostIdResponse503,
        PostV1PostsViewPostIdResponse504,
    ]
]:
    """Log a post view

     Log a post view.

    Args:
        post_id (str): The id of the post. Example: 1234.
        body (PostV1PostsViewPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1PostsViewPostIdResponse200, PostV1PostsViewPostIdResponse400, PostV1PostsViewPostIdResponse401, PostV1PostsViewPostIdResponse403, PostV1PostsViewPostIdResponse404, PostV1PostsViewPostIdResponse422, PostV1PostsViewPostIdResponse429, PostV1PostsViewPostIdResponse500, PostV1PostsViewPostIdResponse502, PostV1PostsViewPostIdResponse503, PostV1PostsViewPostIdResponse504]
    """

    return sync_detailed(
        post_id=post_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1PostsViewPostIdBody,
) -> Response[
    Union[
        PostV1PostsViewPostIdResponse200,
        PostV1PostsViewPostIdResponse400,
        PostV1PostsViewPostIdResponse401,
        PostV1PostsViewPostIdResponse403,
        PostV1PostsViewPostIdResponse404,
        PostV1PostsViewPostIdResponse422,
        PostV1PostsViewPostIdResponse429,
        PostV1PostsViewPostIdResponse500,
        PostV1PostsViewPostIdResponse502,
        PostV1PostsViewPostIdResponse503,
        PostV1PostsViewPostIdResponse504,
    ]
]:
    """Log a post view

     Log a post view.

    Args:
        post_id (str): The id of the post. Example: 1234.
        body (PostV1PostsViewPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1PostsViewPostIdResponse200, PostV1PostsViewPostIdResponse400, PostV1PostsViewPostIdResponse401, PostV1PostsViewPostIdResponse403, PostV1PostsViewPostIdResponse404, PostV1PostsViewPostIdResponse422, PostV1PostsViewPostIdResponse429, PostV1PostsViewPostIdResponse500, PostV1PostsViewPostIdResponse502, PostV1PostsViewPostIdResponse503, PostV1PostsViewPostIdResponse504]]
    """

    kwargs = _get_kwargs(
        post_id=post_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1PostsViewPostIdBody,
) -> Optional[
    Union[
        PostV1PostsViewPostIdResponse200,
        PostV1PostsViewPostIdResponse400,
        PostV1PostsViewPostIdResponse401,
        PostV1PostsViewPostIdResponse403,
        PostV1PostsViewPostIdResponse404,
        PostV1PostsViewPostIdResponse422,
        PostV1PostsViewPostIdResponse429,
        PostV1PostsViewPostIdResponse500,
        PostV1PostsViewPostIdResponse502,
        PostV1PostsViewPostIdResponse503,
        PostV1PostsViewPostIdResponse504,
    ]
]:
    """Log a post view

     Log a post view.

    Args:
        post_id (str): The id of the post. Example: 1234.
        body (PostV1PostsViewPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1PostsViewPostIdResponse200, PostV1PostsViewPostIdResponse400, PostV1PostsViewPostIdResponse401, PostV1PostsViewPostIdResponse403, PostV1PostsViewPostIdResponse404, PostV1PostsViewPostIdResponse422, PostV1PostsViewPostIdResponse429, PostV1PostsViewPostIdResponse500, PostV1PostsViewPostIdResponse502, PostV1PostsViewPostIdResponse503, PostV1PostsViewPostIdResponse504]
    """

    return (
        await asyncio_detailed(
            post_id=post_id,
            client=client,
            body=body,
        )
    ).parsed
