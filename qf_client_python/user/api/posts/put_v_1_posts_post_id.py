from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.put_v1_posts_post_id_body import PutV1PostsPostIdBody
from ...models.put_v1_posts_post_id_response_200 import PutV1PostsPostIdResponse200
from ...models.put_v1_posts_post_id_response_400 import PutV1PostsPostIdResponse400
from ...models.put_v1_posts_post_id_response_401 import PutV1PostsPostIdResponse401
from ...models.put_v1_posts_post_id_response_403 import PutV1PostsPostIdResponse403
from ...models.put_v1_posts_post_id_response_404 import PutV1PostsPostIdResponse404
from ...models.put_v1_posts_post_id_response_422 import PutV1PostsPostIdResponse422
from ...models.put_v1_posts_post_id_response_429 import PutV1PostsPostIdResponse429
from ...models.put_v1_posts_post_id_response_500 import PutV1PostsPostIdResponse500
from ...models.put_v1_posts_post_id_response_502 import PutV1PostsPostIdResponse502
from ...models.put_v1_posts_post_id_response_503 import PutV1PostsPostIdResponse503
from ...models.put_v1_posts_post_id_response_504 import PutV1PostsPostIdResponse504
from ...types import Response


def _get_kwargs(
    post_id: str,
    *,
    body: PutV1PostsPostIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/posts/{post_id}".format(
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
        PutV1PostsPostIdResponse200,
        PutV1PostsPostIdResponse400,
        PutV1PostsPostIdResponse401,
        PutV1PostsPostIdResponse403,
        PutV1PostsPostIdResponse404,
        PutV1PostsPostIdResponse422,
        PutV1PostsPostIdResponse429,
        PutV1PostsPostIdResponse500,
        PutV1PostsPostIdResponse502,
        PutV1PostsPostIdResponse503,
        PutV1PostsPostIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PutV1PostsPostIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PutV1PostsPostIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PutV1PostsPostIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PutV1PostsPostIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PutV1PostsPostIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PutV1PostsPostIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PutV1PostsPostIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PutV1PostsPostIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PutV1PostsPostIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PutV1PostsPostIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PutV1PostsPostIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PutV1PostsPostIdResponse200,
        PutV1PostsPostIdResponse400,
        PutV1PostsPostIdResponse401,
        PutV1PostsPostIdResponse403,
        PutV1PostsPostIdResponse404,
        PutV1PostsPostIdResponse422,
        PutV1PostsPostIdResponse429,
        PutV1PostsPostIdResponse500,
        PutV1PostsPostIdResponse502,
        PutV1PostsPostIdResponse503,
        PutV1PostsPostIdResponse504,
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
    body: PutV1PostsPostIdBody,
) -> Response[
    Union[
        PutV1PostsPostIdResponse200,
        PutV1PostsPostIdResponse400,
        PutV1PostsPostIdResponse401,
        PutV1PostsPostIdResponse403,
        PutV1PostsPostIdResponse404,
        PutV1PostsPostIdResponse422,
        PutV1PostsPostIdResponse429,
        PutV1PostsPostIdResponse500,
        PutV1PostsPostIdResponse502,
        PutV1PostsPostIdResponse503,
        PutV1PostsPostIdResponse504,
    ]
]:
    """Update a post

     Update a post.

    Args:
        post_id (str): The id of the comment to be updated. Example: 1234.
        body (PutV1PostsPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1PostsPostIdResponse200, PutV1PostsPostIdResponse400, PutV1PostsPostIdResponse401, PutV1PostsPostIdResponse403, PutV1PostsPostIdResponse404, PutV1PostsPostIdResponse422, PutV1PostsPostIdResponse429, PutV1PostsPostIdResponse500, PutV1PostsPostIdResponse502, PutV1PostsPostIdResponse503, PutV1PostsPostIdResponse504]]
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
    body: PutV1PostsPostIdBody,
) -> Optional[
    Union[
        PutV1PostsPostIdResponse200,
        PutV1PostsPostIdResponse400,
        PutV1PostsPostIdResponse401,
        PutV1PostsPostIdResponse403,
        PutV1PostsPostIdResponse404,
        PutV1PostsPostIdResponse422,
        PutV1PostsPostIdResponse429,
        PutV1PostsPostIdResponse500,
        PutV1PostsPostIdResponse502,
        PutV1PostsPostIdResponse503,
        PutV1PostsPostIdResponse504,
    ]
]:
    """Update a post

     Update a post.

    Args:
        post_id (str): The id of the comment to be updated. Example: 1234.
        body (PutV1PostsPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1PostsPostIdResponse200, PutV1PostsPostIdResponse400, PutV1PostsPostIdResponse401, PutV1PostsPostIdResponse403, PutV1PostsPostIdResponse404, PutV1PostsPostIdResponse422, PutV1PostsPostIdResponse429, PutV1PostsPostIdResponse500, PutV1PostsPostIdResponse502, PutV1PostsPostIdResponse503, PutV1PostsPostIdResponse504]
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
    body: PutV1PostsPostIdBody,
) -> Response[
    Union[
        PutV1PostsPostIdResponse200,
        PutV1PostsPostIdResponse400,
        PutV1PostsPostIdResponse401,
        PutV1PostsPostIdResponse403,
        PutV1PostsPostIdResponse404,
        PutV1PostsPostIdResponse422,
        PutV1PostsPostIdResponse429,
        PutV1PostsPostIdResponse500,
        PutV1PostsPostIdResponse502,
        PutV1PostsPostIdResponse503,
        PutV1PostsPostIdResponse504,
    ]
]:
    """Update a post

     Update a post.

    Args:
        post_id (str): The id of the comment to be updated. Example: 1234.
        body (PutV1PostsPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1PostsPostIdResponse200, PutV1PostsPostIdResponse400, PutV1PostsPostIdResponse401, PutV1PostsPostIdResponse403, PutV1PostsPostIdResponse404, PutV1PostsPostIdResponse422, PutV1PostsPostIdResponse429, PutV1PostsPostIdResponse500, PutV1PostsPostIdResponse502, PutV1PostsPostIdResponse503, PutV1PostsPostIdResponse504]]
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
    body: PutV1PostsPostIdBody,
) -> Optional[
    Union[
        PutV1PostsPostIdResponse200,
        PutV1PostsPostIdResponse400,
        PutV1PostsPostIdResponse401,
        PutV1PostsPostIdResponse403,
        PutV1PostsPostIdResponse404,
        PutV1PostsPostIdResponse422,
        PutV1PostsPostIdResponse429,
        PutV1PostsPostIdResponse500,
        PutV1PostsPostIdResponse502,
        PutV1PostsPostIdResponse503,
        PutV1PostsPostIdResponse504,
    ]
]:
    """Update a post

     Update a post.

    Args:
        post_id (str): The id of the comment to be updated. Example: 1234.
        body (PutV1PostsPostIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1PostsPostIdResponse200, PutV1PostsPostIdResponse400, PutV1PostsPostIdResponse401, PutV1PostsPostIdResponse403, PutV1PostsPostIdResponse404, PutV1PostsPostIdResponse422, PutV1PostsPostIdResponse429, PutV1PostsPostIdResponse500, PutV1PostsPostIdResponse502, PutV1PostsPostIdResponse503, PutV1PostsPostIdResponse504]
    """

    return (
        await asyncio_detailed(
            post_id=post_id,
            client=client,
            body=body,
        )
    ).parsed
