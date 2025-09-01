from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_infos_response_200 import ChapterInfosResponse200
from ...models.chapter_infos_response_400 import ChapterInfosResponse400
from ...models.chapter_infos_response_401 import ChapterInfosResponse401
from ...models.chapter_infos_response_403 import ChapterInfosResponse403
from ...models.chapter_infos_response_404 import ChapterInfosResponse404
from ...models.chapter_infos_response_422 import ChapterInfosResponse422
from ...models.chapter_infos_response_429 import ChapterInfosResponse429
from ...models.chapter_infos_response_500 import ChapterInfosResponse500
from ...models.chapter_infos_response_502 import ChapterInfosResponse502
from ...models.chapter_infos_response_503 import ChapterInfosResponse503
from ...models.chapter_infos_response_504 import ChapterInfosResponse504
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/chapter_infos",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterInfosResponse200,
        ChapterInfosResponse400,
        ChapterInfosResponse401,
        ChapterInfosResponse403,
        ChapterInfosResponse404,
        ChapterInfosResponse422,
        ChapterInfosResponse429,
        ChapterInfosResponse500,
        ChapterInfosResponse502,
        ChapterInfosResponse503,
        ChapterInfosResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterInfosResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterInfosResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterInfosResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterInfosResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterInfosResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterInfosResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterInfosResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterInfosResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterInfosResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterInfosResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterInfosResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterInfosResponse200,
        ChapterInfosResponse400,
        ChapterInfosResponse401,
        ChapterInfosResponse403,
        ChapterInfosResponse404,
        ChapterInfosResponse422,
        ChapterInfosResponse429,
        ChapterInfosResponse500,
        ChapterInfosResponse502,
        ChapterInfosResponse503,
        ChapterInfosResponse504,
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
) -> Response[
    Union[
        ChapterInfosResponse200,
        ChapterInfosResponse400,
        ChapterInfosResponse401,
        ChapterInfosResponse403,
        ChapterInfosResponse404,
        ChapterInfosResponse422,
        ChapterInfosResponse429,
        ChapterInfosResponse500,
        ChapterInfosResponse502,
        ChapterInfosResponse503,
        ChapterInfosResponse504,
    ]
]:
    """Chapter Infos

     Get list of chapter info we've in different languages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterInfosResponse200, ChapterInfosResponse400, ChapterInfosResponse401, ChapterInfosResponse403, ChapterInfosResponse404, ChapterInfosResponse422, ChapterInfosResponse429, ChapterInfosResponse500, ChapterInfosResponse502, ChapterInfosResponse503, ChapterInfosResponse504]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterInfosResponse200,
        ChapterInfosResponse400,
        ChapterInfosResponse401,
        ChapterInfosResponse403,
        ChapterInfosResponse404,
        ChapterInfosResponse422,
        ChapterInfosResponse429,
        ChapterInfosResponse500,
        ChapterInfosResponse502,
        ChapterInfosResponse503,
        ChapterInfosResponse504,
    ]
]:
    """Chapter Infos

     Get list of chapter info we've in different languages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterInfosResponse200, ChapterInfosResponse400, ChapterInfosResponse401, ChapterInfosResponse403, ChapterInfosResponse404, ChapterInfosResponse422, ChapterInfosResponse429, ChapterInfosResponse500, ChapterInfosResponse502, ChapterInfosResponse503, ChapterInfosResponse504]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterInfosResponse200,
        ChapterInfosResponse400,
        ChapterInfosResponse401,
        ChapterInfosResponse403,
        ChapterInfosResponse404,
        ChapterInfosResponse422,
        ChapterInfosResponse429,
        ChapterInfosResponse500,
        ChapterInfosResponse502,
        ChapterInfosResponse503,
        ChapterInfosResponse504,
    ]
]:
    """Chapter Infos

     Get list of chapter info we've in different languages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterInfosResponse200, ChapterInfosResponse400, ChapterInfosResponse401, ChapterInfosResponse403, ChapterInfosResponse404, ChapterInfosResponse422, ChapterInfosResponse429, ChapterInfosResponse500, ChapterInfosResponse502, ChapterInfosResponse503, ChapterInfosResponse504]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterInfosResponse200,
        ChapterInfosResponse400,
        ChapterInfosResponse401,
        ChapterInfosResponse403,
        ChapterInfosResponse404,
        ChapterInfosResponse422,
        ChapterInfosResponse429,
        ChapterInfosResponse500,
        ChapterInfosResponse502,
        ChapterInfosResponse503,
        ChapterInfosResponse504,
    ]
]:
    """Chapter Infos

     Get list of chapter info we've in different languages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterInfosResponse200, ChapterInfosResponse400, ChapterInfosResponse401, ChapterInfosResponse403, ChapterInfosResponse404, ChapterInfosResponse422, ChapterInfosResponse429, ChapterInfosResponse500, ChapterInfosResponse502, ChapterInfosResponse503, ChapterInfosResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
