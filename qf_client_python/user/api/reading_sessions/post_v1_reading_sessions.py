from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_reading_sessions_body import PostV1ReadingSessionsBody
from ...models.post_v1_reading_sessions_response_200 import (
    PostV1ReadingSessionsResponse200,
)
from ...models.post_v1_reading_sessions_response_400 import (
    PostV1ReadingSessionsResponse400,
)
from ...models.post_v1_reading_sessions_response_401 import (
    PostV1ReadingSessionsResponse401,
)
from ...models.post_v1_reading_sessions_response_403 import (
    PostV1ReadingSessionsResponse403,
)
from ...models.post_v1_reading_sessions_response_404 import (
    PostV1ReadingSessionsResponse404,
)
from ...models.post_v1_reading_sessions_response_422 import (
    PostV1ReadingSessionsResponse422,
)
from ...models.post_v1_reading_sessions_response_429 import (
    PostV1ReadingSessionsResponse429,
)
from ...models.post_v1_reading_sessions_response_500 import (
    PostV1ReadingSessionsResponse500,
)
from ...models.post_v1_reading_sessions_response_502 import (
    PostV1ReadingSessionsResponse502,
)
from ...models.post_v1_reading_sessions_response_503 import (
    PostV1ReadingSessionsResponse503,
)
from ...models.post_v1_reading_sessions_response_504 import (
    PostV1ReadingSessionsResponse504,
)
from ...types import Response


def _get_kwargs(
    *,
    body: PostV1ReadingSessionsBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/reading-sessions/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1ReadingSessionsResponse200,
        PostV1ReadingSessionsResponse400,
        PostV1ReadingSessionsResponse401,
        PostV1ReadingSessionsResponse403,
        PostV1ReadingSessionsResponse404,
        PostV1ReadingSessionsResponse422,
        PostV1ReadingSessionsResponse429,
        PostV1ReadingSessionsResponse500,
        PostV1ReadingSessionsResponse502,
        PostV1ReadingSessionsResponse503,
        PostV1ReadingSessionsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1ReadingSessionsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1ReadingSessionsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1ReadingSessionsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1ReadingSessionsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1ReadingSessionsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1ReadingSessionsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1ReadingSessionsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1ReadingSessionsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1ReadingSessionsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1ReadingSessionsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1ReadingSessionsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1ReadingSessionsResponse200,
        PostV1ReadingSessionsResponse400,
        PostV1ReadingSessionsResponse401,
        PostV1ReadingSessionsResponse403,
        PostV1ReadingSessionsResponse404,
        PostV1ReadingSessionsResponse422,
        PostV1ReadingSessionsResponse429,
        PostV1ReadingSessionsResponse500,
        PostV1ReadingSessionsResponse502,
        PostV1ReadingSessionsResponse503,
        PostV1ReadingSessionsResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1ReadingSessionsBody,
) -> Response[
    Union[
        PostV1ReadingSessionsResponse200,
        PostV1ReadingSessionsResponse400,
        PostV1ReadingSessionsResponse401,
        PostV1ReadingSessionsResponse403,
        PostV1ReadingSessionsResponse404,
        PostV1ReadingSessionsResponse422,
        PostV1ReadingSessionsResponse429,
        PostV1ReadingSessionsResponse500,
        PostV1ReadingSessionsResponse502,
        PostV1ReadingSessionsResponse503,
        PostV1ReadingSessionsResponse504,
    ]
]:
    """Add or update user reading session

     Create or update an existing reading session. Reading session is used to keep track of recently read
    Ayahs. A new reading session will be created if the user does not have an existing one in the past
    20 minutes, otherwise, the existing reading session will be updated with the latest read Ayah.

    Args:
        body (PostV1ReadingSessionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1ReadingSessionsResponse200, PostV1ReadingSessionsResponse400, PostV1ReadingSessionsResponse401, PostV1ReadingSessionsResponse403, PostV1ReadingSessionsResponse404, PostV1ReadingSessionsResponse422, PostV1ReadingSessionsResponse429, PostV1ReadingSessionsResponse500, PostV1ReadingSessionsResponse502, PostV1ReadingSessionsResponse503, PostV1ReadingSessionsResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1ReadingSessionsBody,
) -> Optional[
    Union[
        PostV1ReadingSessionsResponse200,
        PostV1ReadingSessionsResponse400,
        PostV1ReadingSessionsResponse401,
        PostV1ReadingSessionsResponse403,
        PostV1ReadingSessionsResponse404,
        PostV1ReadingSessionsResponse422,
        PostV1ReadingSessionsResponse429,
        PostV1ReadingSessionsResponse500,
        PostV1ReadingSessionsResponse502,
        PostV1ReadingSessionsResponse503,
        PostV1ReadingSessionsResponse504,
    ]
]:
    """Add or update user reading session

     Create or update an existing reading session. Reading session is used to keep track of recently read
    Ayahs. A new reading session will be created if the user does not have an existing one in the past
    20 minutes, otherwise, the existing reading session will be updated with the latest read Ayah.

    Args:
        body (PostV1ReadingSessionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1ReadingSessionsResponse200, PostV1ReadingSessionsResponse400, PostV1ReadingSessionsResponse401, PostV1ReadingSessionsResponse403, PostV1ReadingSessionsResponse404, PostV1ReadingSessionsResponse422, PostV1ReadingSessionsResponse429, PostV1ReadingSessionsResponse500, PostV1ReadingSessionsResponse502, PostV1ReadingSessionsResponse503, PostV1ReadingSessionsResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1ReadingSessionsBody,
) -> Response[
    Union[
        PostV1ReadingSessionsResponse200,
        PostV1ReadingSessionsResponse400,
        PostV1ReadingSessionsResponse401,
        PostV1ReadingSessionsResponse403,
        PostV1ReadingSessionsResponse404,
        PostV1ReadingSessionsResponse422,
        PostV1ReadingSessionsResponse429,
        PostV1ReadingSessionsResponse500,
        PostV1ReadingSessionsResponse502,
        PostV1ReadingSessionsResponse503,
        PostV1ReadingSessionsResponse504,
    ]
]:
    """Add or update user reading session

     Create or update an existing reading session. Reading session is used to keep track of recently read
    Ayahs. A new reading session will be created if the user does not have an existing one in the past
    20 minutes, otherwise, the existing reading session will be updated with the latest read Ayah.

    Args:
        body (PostV1ReadingSessionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1ReadingSessionsResponse200, PostV1ReadingSessionsResponse400, PostV1ReadingSessionsResponse401, PostV1ReadingSessionsResponse403, PostV1ReadingSessionsResponse404, PostV1ReadingSessionsResponse422, PostV1ReadingSessionsResponse429, PostV1ReadingSessionsResponse500, PostV1ReadingSessionsResponse502, PostV1ReadingSessionsResponse503, PostV1ReadingSessionsResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1ReadingSessionsBody,
) -> Optional[
    Union[
        PostV1ReadingSessionsResponse200,
        PostV1ReadingSessionsResponse400,
        PostV1ReadingSessionsResponse401,
        PostV1ReadingSessionsResponse403,
        PostV1ReadingSessionsResponse404,
        PostV1ReadingSessionsResponse422,
        PostV1ReadingSessionsResponse429,
        PostV1ReadingSessionsResponse500,
        PostV1ReadingSessionsResponse502,
        PostV1ReadingSessionsResponse503,
        PostV1ReadingSessionsResponse504,
    ]
]:
    """Add or update user reading session

     Create or update an existing reading session. Reading session is used to keep track of recently read
    Ayahs. A new reading session will be created if the user does not have an existing one in the past
    20 minutes, otherwise, the existing reading session will be updated with the latest read Ayah.

    Args:
        body (PostV1ReadingSessionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1ReadingSessionsResponse200, PostV1ReadingSessionsResponse400, PostV1ReadingSessionsResponse401, PostV1ReadingSessionsResponse403, PostV1ReadingSessionsResponse404, PostV1ReadingSessionsResponse422, PostV1ReadingSessionsResponse429, PostV1ReadingSessionsResponse500, PostV1ReadingSessionsResponse502, PostV1ReadingSessionsResponse503, PostV1ReadingSessionsResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
