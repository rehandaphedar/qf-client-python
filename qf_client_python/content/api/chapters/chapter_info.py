from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_info_response_200 import ChapterInfoResponse200
from ...models.chapter_info_response_400 import ChapterInfoResponse400
from ...models.chapter_info_response_401 import ChapterInfoResponse401
from ...models.chapter_info_response_403 import ChapterInfoResponse403
from ...models.chapter_info_response_404 import ChapterInfoResponse404
from ...models.chapter_info_response_422 import ChapterInfoResponse422
from ...models.chapter_info_response_429 import ChapterInfoResponse429
from ...models.chapter_info_response_500 import ChapterInfoResponse500
from ...models.chapter_info_response_502 import ChapterInfoResponse502
from ...models.chapter_info_response_503 import ChapterInfoResponse503
from ...models.chapter_info_response_504 import ChapterInfoResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chapter_id: int,
    *,
    language: Union[Unset, str] = "en",
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/chapters/{chapter_id}/info".format(
            chapter_id=chapter_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterInfoResponse200,
        ChapterInfoResponse400,
        ChapterInfoResponse401,
        ChapterInfoResponse403,
        ChapterInfoResponse404,
        ChapterInfoResponse422,
        ChapterInfoResponse429,
        ChapterInfoResponse500,
        ChapterInfoResponse502,
        ChapterInfoResponse503,
        ChapterInfoResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterInfoResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterInfoResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterInfoResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterInfoResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterInfoResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterInfoResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterInfoResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterInfoResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterInfoResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterInfoResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterInfoResponse200,
        ChapterInfoResponse400,
        ChapterInfoResponse401,
        ChapterInfoResponse403,
        ChapterInfoResponse404,
        ChapterInfoResponse422,
        ChapterInfoResponse429,
        ChapterInfoResponse500,
        ChapterInfoResponse502,
        ChapterInfoResponse503,
        ChapterInfoResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chapter_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterInfoResponse200,
        ChapterInfoResponse400,
        ChapterInfoResponse401,
        ChapterInfoResponse403,
        ChapterInfoResponse404,
        ChapterInfoResponse422,
        ChapterInfoResponse429,
        ChapterInfoResponse500,
        ChapterInfoResponse502,
        ChapterInfoResponse503,
        ChapterInfoResponse504,
    ]
]:
    """Get Chapter Info

     Get Chapter Info in specific language. Default to `English`.

    Args:
        chapter_id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterInfoResponse200, ChapterInfoResponse400, ChapterInfoResponse401, ChapterInfoResponse403, ChapterInfoResponse404, ChapterInfoResponse422, ChapterInfoResponse429, ChapterInfoResponse500, ChapterInfoResponse502, ChapterInfoResponse503, ChapterInfoResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_id=chapter_id,
        language=language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chapter_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterInfoResponse200,
        ChapterInfoResponse400,
        ChapterInfoResponse401,
        ChapterInfoResponse403,
        ChapterInfoResponse404,
        ChapterInfoResponse422,
        ChapterInfoResponse429,
        ChapterInfoResponse500,
        ChapterInfoResponse502,
        ChapterInfoResponse503,
        ChapterInfoResponse504,
    ]
]:
    """Get Chapter Info

     Get Chapter Info in specific language. Default to `English`.

    Args:
        chapter_id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterInfoResponse200, ChapterInfoResponse400, ChapterInfoResponse401, ChapterInfoResponse403, ChapterInfoResponse404, ChapterInfoResponse422, ChapterInfoResponse429, ChapterInfoResponse500, ChapterInfoResponse502, ChapterInfoResponse503, ChapterInfoResponse504]
    """

    return sync_detailed(
        chapter_id=chapter_id,
        client=client,
        language=language,
    ).parsed


async def asyncio_detailed(
    chapter_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterInfoResponse200,
        ChapterInfoResponse400,
        ChapterInfoResponse401,
        ChapterInfoResponse403,
        ChapterInfoResponse404,
        ChapterInfoResponse422,
        ChapterInfoResponse429,
        ChapterInfoResponse500,
        ChapterInfoResponse502,
        ChapterInfoResponse503,
        ChapterInfoResponse504,
    ]
]:
    """Get Chapter Info

     Get Chapter Info in specific language. Default to `English`.

    Args:
        chapter_id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterInfoResponse200, ChapterInfoResponse400, ChapterInfoResponse401, ChapterInfoResponse403, ChapterInfoResponse404, ChapterInfoResponse422, ChapterInfoResponse429, ChapterInfoResponse500, ChapterInfoResponse502, ChapterInfoResponse503, ChapterInfoResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_id=chapter_id,
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chapter_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterInfoResponse200,
        ChapterInfoResponse400,
        ChapterInfoResponse401,
        ChapterInfoResponse403,
        ChapterInfoResponse404,
        ChapterInfoResponse422,
        ChapterInfoResponse429,
        ChapterInfoResponse500,
        ChapterInfoResponse502,
        ChapterInfoResponse503,
        ChapterInfoResponse504,
    ]
]:
    """Get Chapter Info

     Get Chapter Info in specific language. Default to `English`.

    Args:
        chapter_id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterInfoResponse200, ChapterInfoResponse400, ChapterInfoResponse401, ChapterInfoResponse403, ChapterInfoResponse404, ChapterInfoResponse422, ChapterInfoResponse429, ChapterInfoResponse500, ChapterInfoResponse502, ChapterInfoResponse503, ChapterInfoResponse504]
    """

    return (
        await asyncio_detailed(
            chapter_id=chapter_id,
            client=client,
            language=language,
        )
    ).parsed
