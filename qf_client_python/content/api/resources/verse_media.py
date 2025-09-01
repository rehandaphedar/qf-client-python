from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verse_media_response_200 import VerseMediaResponse200
from ...models.verse_media_response_400 import VerseMediaResponse400
from ...models.verse_media_response_401 import VerseMediaResponse401
from ...models.verse_media_response_403 import VerseMediaResponse403
from ...models.verse_media_response_404 import VerseMediaResponse404
from ...models.verse_media_response_422 import VerseMediaResponse422
from ...models.verse_media_response_429 import VerseMediaResponse429
from ...models.verse_media_response_500 import VerseMediaResponse500
from ...models.verse_media_response_502 import VerseMediaResponse502
from ...models.verse_media_response_503 import VerseMediaResponse503
from ...models.verse_media_response_504 import VerseMediaResponse504
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/verse_media",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        VerseMediaResponse200,
        VerseMediaResponse400,
        VerseMediaResponse401,
        VerseMediaResponse403,
        VerseMediaResponse404,
        VerseMediaResponse422,
        VerseMediaResponse429,
        VerseMediaResponse500,
        VerseMediaResponse502,
        VerseMediaResponse503,
        VerseMediaResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = VerseMediaResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = VerseMediaResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = VerseMediaResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = VerseMediaResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = VerseMediaResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = VerseMediaResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = VerseMediaResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = VerseMediaResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = VerseMediaResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = VerseMediaResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = VerseMediaResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        VerseMediaResponse200,
        VerseMediaResponse400,
        VerseMediaResponse401,
        VerseMediaResponse403,
        VerseMediaResponse404,
        VerseMediaResponse422,
        VerseMediaResponse429,
        VerseMediaResponse500,
        VerseMediaResponse502,
        VerseMediaResponse503,
        VerseMediaResponse504,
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
        VerseMediaResponse200,
        VerseMediaResponse400,
        VerseMediaResponse401,
        VerseMediaResponse403,
        VerseMediaResponse404,
        VerseMediaResponse422,
        VerseMediaResponse429,
        VerseMediaResponse500,
        VerseMediaResponse502,
        VerseMediaResponse503,
        VerseMediaResponse504,
    ]
]:
    """Verse Media

     Get media related to the verse.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[VerseMediaResponse200, VerseMediaResponse400, VerseMediaResponse401, VerseMediaResponse403, VerseMediaResponse404, VerseMediaResponse422, VerseMediaResponse429, VerseMediaResponse500, VerseMediaResponse502, VerseMediaResponse503, VerseMediaResponse504]]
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
        VerseMediaResponse200,
        VerseMediaResponse400,
        VerseMediaResponse401,
        VerseMediaResponse403,
        VerseMediaResponse404,
        VerseMediaResponse422,
        VerseMediaResponse429,
        VerseMediaResponse500,
        VerseMediaResponse502,
        VerseMediaResponse503,
        VerseMediaResponse504,
    ]
]:
    """Verse Media

     Get media related to the verse.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[VerseMediaResponse200, VerseMediaResponse400, VerseMediaResponse401, VerseMediaResponse403, VerseMediaResponse404, VerseMediaResponse422, VerseMediaResponse429, VerseMediaResponse500, VerseMediaResponse502, VerseMediaResponse503, VerseMediaResponse504]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        VerseMediaResponse200,
        VerseMediaResponse400,
        VerseMediaResponse401,
        VerseMediaResponse403,
        VerseMediaResponse404,
        VerseMediaResponse422,
        VerseMediaResponse429,
        VerseMediaResponse500,
        VerseMediaResponse502,
        VerseMediaResponse503,
        VerseMediaResponse504,
    ]
]:
    """Verse Media

     Get media related to the verse.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[VerseMediaResponse200, VerseMediaResponse400, VerseMediaResponse401, VerseMediaResponse403, VerseMediaResponse404, VerseMediaResponse422, VerseMediaResponse429, VerseMediaResponse500, VerseMediaResponse502, VerseMediaResponse503, VerseMediaResponse504]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        VerseMediaResponse200,
        VerseMediaResponse400,
        VerseMediaResponse401,
        VerseMediaResponse403,
        VerseMediaResponse404,
        VerseMediaResponse422,
        VerseMediaResponse429,
        VerseMediaResponse500,
        VerseMediaResponse502,
        VerseMediaResponse503,
        VerseMediaResponse504,
    ]
]:
    """Verse Media

     Get media related to the verse.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[VerseMediaResponse200, VerseMediaResponse400, VerseMediaResponse401, VerseMediaResponse403, VerseMediaResponse404, VerseMediaResponse422, VerseMediaResponse429, VerseMediaResponse500, VerseMediaResponse502, VerseMediaResponse503, VerseMediaResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
