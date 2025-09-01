from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_reciters_response_200 import ChapterRecitersResponse200
from ...models.chapter_reciters_response_400 import ChapterRecitersResponse400
from ...models.chapter_reciters_response_401 import ChapterRecitersResponse401
from ...models.chapter_reciters_response_403 import ChapterRecitersResponse403
from ...models.chapter_reciters_response_404 import ChapterRecitersResponse404
from ...models.chapter_reciters_response_422 import ChapterRecitersResponse422
from ...models.chapter_reciters_response_429 import ChapterRecitersResponse429
from ...models.chapter_reciters_response_500 import ChapterRecitersResponse500
from ...models.chapter_reciters_response_502 import ChapterRecitersResponse502
from ...models.chapter_reciters_response_503 import ChapterRecitersResponse503
from ...models.chapter_reciters_response_504 import ChapterRecitersResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    language: Union[Unset, str] = "en",
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/chapter_reciters",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterRecitersResponse200,
        ChapterRecitersResponse400,
        ChapterRecitersResponse401,
        ChapterRecitersResponse403,
        ChapterRecitersResponse404,
        ChapterRecitersResponse422,
        ChapterRecitersResponse429,
        ChapterRecitersResponse500,
        ChapterRecitersResponse502,
        ChapterRecitersResponse503,
        ChapterRecitersResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterRecitersResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterRecitersResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterRecitersResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterRecitersResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterRecitersResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterRecitersResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterRecitersResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterRecitersResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterRecitersResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterRecitersResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterRecitersResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterRecitersResponse200,
        ChapterRecitersResponse400,
        ChapterRecitersResponse401,
        ChapterRecitersResponse403,
        ChapterRecitersResponse404,
        ChapterRecitersResponse422,
        ChapterRecitersResponse429,
        ChapterRecitersResponse500,
        ChapterRecitersResponse502,
        ChapterRecitersResponse503,
        ChapterRecitersResponse504,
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
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterRecitersResponse200,
        ChapterRecitersResponse400,
        ChapterRecitersResponse401,
        ChapterRecitersResponse403,
        ChapterRecitersResponse404,
        ChapterRecitersResponse422,
        ChapterRecitersResponse429,
        ChapterRecitersResponse500,
        ChapterRecitersResponse502,
        ChapterRecitersResponse503,
        ChapterRecitersResponse504,
    ]
]:
    """List of Chapter Reciters

     Get list of Chapter Reciter.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterRecitersResponse200, ChapterRecitersResponse400, ChapterRecitersResponse401, ChapterRecitersResponse403, ChapterRecitersResponse404, ChapterRecitersResponse422, ChapterRecitersResponse429, ChapterRecitersResponse500, ChapterRecitersResponse502, ChapterRecitersResponse503, ChapterRecitersResponse504]]
    """

    kwargs = _get_kwargs(
        language=language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterRecitersResponse200,
        ChapterRecitersResponse400,
        ChapterRecitersResponse401,
        ChapterRecitersResponse403,
        ChapterRecitersResponse404,
        ChapterRecitersResponse422,
        ChapterRecitersResponse429,
        ChapterRecitersResponse500,
        ChapterRecitersResponse502,
        ChapterRecitersResponse503,
        ChapterRecitersResponse504,
    ]
]:
    """List of Chapter Reciters

     Get list of Chapter Reciter.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterRecitersResponse200, ChapterRecitersResponse400, ChapterRecitersResponse401, ChapterRecitersResponse403, ChapterRecitersResponse404, ChapterRecitersResponse422, ChapterRecitersResponse429, ChapterRecitersResponse500, ChapterRecitersResponse502, ChapterRecitersResponse503, ChapterRecitersResponse504]
    """

    return sync_detailed(
        client=client,
        language=language,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterRecitersResponse200,
        ChapterRecitersResponse400,
        ChapterRecitersResponse401,
        ChapterRecitersResponse403,
        ChapterRecitersResponse404,
        ChapterRecitersResponse422,
        ChapterRecitersResponse429,
        ChapterRecitersResponse500,
        ChapterRecitersResponse502,
        ChapterRecitersResponse503,
        ChapterRecitersResponse504,
    ]
]:
    """List of Chapter Reciters

     Get list of Chapter Reciter.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterRecitersResponse200, ChapterRecitersResponse400, ChapterRecitersResponse401, ChapterRecitersResponse403, ChapterRecitersResponse404, ChapterRecitersResponse422, ChapterRecitersResponse429, ChapterRecitersResponse500, ChapterRecitersResponse502, ChapterRecitersResponse503, ChapterRecitersResponse504]]
    """

    kwargs = _get_kwargs(
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterRecitersResponse200,
        ChapterRecitersResponse400,
        ChapterRecitersResponse401,
        ChapterRecitersResponse403,
        ChapterRecitersResponse404,
        ChapterRecitersResponse422,
        ChapterRecitersResponse429,
        ChapterRecitersResponse500,
        ChapterRecitersResponse502,
        ChapterRecitersResponse503,
        ChapterRecitersResponse504,
    ]
]:
    """List of Chapter Reciters

     Get list of Chapter Reciter.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterRecitersResponse200, ChapterRecitersResponse400, ChapterRecitersResponse401, ChapterRecitersResponse403, ChapterRecitersResponse404, ChapterRecitersResponse422, ChapterRecitersResponse429, ChapterRecitersResponse500, ChapterRecitersResponse502, ChapterRecitersResponse503, ChapterRecitersResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            language=language,
        )
    ).parsed
