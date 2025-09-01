from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_response_200 import ChapterResponse200
from ...models.chapter_response_400 import ChapterResponse400
from ...models.chapter_response_401 import ChapterResponse401
from ...models.chapter_response_403 import ChapterResponse403
from ...models.chapter_response_404 import ChapterResponse404
from ...models.chapter_response_422 import ChapterResponse422
from ...models.chapter_response_429 import ChapterResponse429
from ...models.chapter_response_500 import ChapterResponse500
from ...models.chapter_response_502 import ChapterResponse502
from ...models.chapter_response_503 import ChapterResponse503
from ...models.chapter_response_504 import ChapterResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: int,
    *,
    language: Union[Unset, str] = "en",
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/chapters/{id}".format(
            id=id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterResponse200,
        ChapterResponse400,
        ChapterResponse401,
        ChapterResponse403,
        ChapterResponse404,
        ChapterResponse422,
        ChapterResponse429,
        ChapterResponse500,
        ChapterResponse502,
        ChapterResponse503,
        ChapterResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterResponse200,
        ChapterResponse400,
        ChapterResponse401,
        ChapterResponse403,
        ChapterResponse404,
        ChapterResponse422,
        ChapterResponse429,
        ChapterResponse500,
        ChapterResponse502,
        ChapterResponse503,
        ChapterResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterResponse200,
        ChapterResponse400,
        ChapterResponse401,
        ChapterResponse403,
        ChapterResponse404,
        ChapterResponse422,
        ChapterResponse429,
        ChapterResponse500,
        ChapterResponse502,
        ChapterResponse503,
        ChapterResponse504,
    ]
]:
    """Get Chapter

     Get details of a single Chapter.

    Args:
        id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterResponse200, ChapterResponse400, ChapterResponse401, ChapterResponse403, ChapterResponse404, ChapterResponse422, ChapterResponse429, ChapterResponse500, ChapterResponse502, ChapterResponse503, ChapterResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        language=language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterResponse200,
        ChapterResponse400,
        ChapterResponse401,
        ChapterResponse403,
        ChapterResponse404,
        ChapterResponse422,
        ChapterResponse429,
        ChapterResponse500,
        ChapterResponse502,
        ChapterResponse503,
        ChapterResponse504,
    ]
]:
    """Get Chapter

     Get details of a single Chapter.

    Args:
        id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterResponse200, ChapterResponse400, ChapterResponse401, ChapterResponse403, ChapterResponse404, ChapterResponse422, ChapterResponse429, ChapterResponse500, ChapterResponse502, ChapterResponse503, ChapterResponse504]
    """

    return sync_detailed(
        id=id,
        client=client,
        language=language,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterResponse200,
        ChapterResponse400,
        ChapterResponse401,
        ChapterResponse403,
        ChapterResponse404,
        ChapterResponse422,
        ChapterResponse429,
        ChapterResponse500,
        ChapterResponse502,
        ChapterResponse503,
        ChapterResponse504,
    ]
]:
    """Get Chapter

     Get details of a single Chapter.

    Args:
        id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterResponse200, ChapterResponse400, ChapterResponse401, ChapterResponse403, ChapterResponse404, ChapterResponse422, ChapterResponse429, ChapterResponse500, ChapterResponse502, ChapterResponse503, ChapterResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterResponse200,
        ChapterResponse400,
        ChapterResponse401,
        ChapterResponse403,
        ChapterResponse404,
        ChapterResponse422,
        ChapterResponse429,
        ChapterResponse500,
        ChapterResponse502,
        ChapterResponse503,
        ChapterResponse504,
    ]
]:
    """Get Chapter

     Get details of a single Chapter.

    Args:
        id (int):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterResponse200, ChapterResponse400, ChapterResponse401, ChapterResponse403, ChapterResponse404, ChapterResponse422, ChapterResponse429, ChapterResponse500, ChapterResponse502, ChapterResponse503, ChapterResponse504]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            language=language,
        )
    ).parsed
