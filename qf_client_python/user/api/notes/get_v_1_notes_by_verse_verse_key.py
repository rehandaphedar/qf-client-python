from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_notes_by_verse_verse_key_response_200 import (
    GetV1NotesByVerseVerseKeyResponse200,
)
from ...models.get_v1_notes_by_verse_verse_key_response_400 import (
    GetV1NotesByVerseVerseKeyResponse400,
)
from ...models.get_v1_notes_by_verse_verse_key_response_401 import (
    GetV1NotesByVerseVerseKeyResponse401,
)
from ...models.get_v1_notes_by_verse_verse_key_response_403 import (
    GetV1NotesByVerseVerseKeyResponse403,
)
from ...models.get_v1_notes_by_verse_verse_key_response_404 import (
    GetV1NotesByVerseVerseKeyResponse404,
)
from ...models.get_v1_notes_by_verse_verse_key_response_422 import (
    GetV1NotesByVerseVerseKeyResponse422,
)
from ...models.get_v1_notes_by_verse_verse_key_response_429 import (
    GetV1NotesByVerseVerseKeyResponse429,
)
from ...models.get_v1_notes_by_verse_verse_key_response_500 import (
    GetV1NotesByVerseVerseKeyResponse500,
)
from ...models.get_v1_notes_by_verse_verse_key_response_502 import (
    GetV1NotesByVerseVerseKeyResponse502,
)
from ...models.get_v1_notes_by_verse_verse_key_response_503 import (
    GetV1NotesByVerseVerseKeyResponse503,
)
from ...models.get_v1_notes_by_verse_verse_key_response_504 import (
    GetV1NotesByVerseVerseKeyResponse504,
)
from ...types import Response


def _get_kwargs(
    verse_key: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notes/by-verse/{verse_key}".format(
            verse_key=verse_key,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1NotesByVerseVerseKeyResponse200,
        GetV1NotesByVerseVerseKeyResponse400,
        GetV1NotesByVerseVerseKeyResponse401,
        GetV1NotesByVerseVerseKeyResponse403,
        GetV1NotesByVerseVerseKeyResponse404,
        GetV1NotesByVerseVerseKeyResponse422,
        GetV1NotesByVerseVerseKeyResponse429,
        GetV1NotesByVerseVerseKeyResponse500,
        GetV1NotesByVerseVerseKeyResponse502,
        GetV1NotesByVerseVerseKeyResponse503,
        GetV1NotesByVerseVerseKeyResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1NotesByVerseVerseKeyResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1NotesByVerseVerseKeyResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1NotesByVerseVerseKeyResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1NotesByVerseVerseKeyResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1NotesByVerseVerseKeyResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1NotesByVerseVerseKeyResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1NotesByVerseVerseKeyResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1NotesByVerseVerseKeyResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1NotesByVerseVerseKeyResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1NotesByVerseVerseKeyResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1NotesByVerseVerseKeyResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1NotesByVerseVerseKeyResponse200,
        GetV1NotesByVerseVerseKeyResponse400,
        GetV1NotesByVerseVerseKeyResponse401,
        GetV1NotesByVerseVerseKeyResponse403,
        GetV1NotesByVerseVerseKeyResponse404,
        GetV1NotesByVerseVerseKeyResponse422,
        GetV1NotesByVerseVerseKeyResponse429,
        GetV1NotesByVerseVerseKeyResponse500,
        GetV1NotesByVerseVerseKeyResponse502,
        GetV1NotesByVerseVerseKeyResponse503,
        GetV1NotesByVerseVerseKeyResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        GetV1NotesByVerseVerseKeyResponse200,
        GetV1NotesByVerseVerseKeyResponse400,
        GetV1NotesByVerseVerseKeyResponse401,
        GetV1NotesByVerseVerseKeyResponse403,
        GetV1NotesByVerseVerseKeyResponse404,
        GetV1NotesByVerseVerseKeyResponse422,
        GetV1NotesByVerseVerseKeyResponse429,
        GetV1NotesByVerseVerseKeyResponse500,
        GetV1NotesByVerseVerseKeyResponse502,
        GetV1NotesByVerseVerseKeyResponse503,
        GetV1NotesByVerseVerseKeyResponse504,
    ]
]:
    """Get notes by verse

     Retrieve notes by a specific verse.

    Args:
        verse_key (str): The verse key for which notes are being requested. Example: 2:255.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesByVerseVerseKeyResponse200, GetV1NotesByVerseVerseKeyResponse400, GetV1NotesByVerseVerseKeyResponse401, GetV1NotesByVerseVerseKeyResponse403, GetV1NotesByVerseVerseKeyResponse404, GetV1NotesByVerseVerseKeyResponse422, GetV1NotesByVerseVerseKeyResponse429, GetV1NotesByVerseVerseKeyResponse500, GetV1NotesByVerseVerseKeyResponse502, GetV1NotesByVerseVerseKeyResponse503, GetV1NotesByVerseVerseKeyResponse504]]
    """

    kwargs = _get_kwargs(
        verse_key=verse_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        GetV1NotesByVerseVerseKeyResponse200,
        GetV1NotesByVerseVerseKeyResponse400,
        GetV1NotesByVerseVerseKeyResponse401,
        GetV1NotesByVerseVerseKeyResponse403,
        GetV1NotesByVerseVerseKeyResponse404,
        GetV1NotesByVerseVerseKeyResponse422,
        GetV1NotesByVerseVerseKeyResponse429,
        GetV1NotesByVerseVerseKeyResponse500,
        GetV1NotesByVerseVerseKeyResponse502,
        GetV1NotesByVerseVerseKeyResponse503,
        GetV1NotesByVerseVerseKeyResponse504,
    ]
]:
    """Get notes by verse

     Retrieve notes by a specific verse.

    Args:
        verse_key (str): The verse key for which notes are being requested. Example: 2:255.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesByVerseVerseKeyResponse200, GetV1NotesByVerseVerseKeyResponse400, GetV1NotesByVerseVerseKeyResponse401, GetV1NotesByVerseVerseKeyResponse403, GetV1NotesByVerseVerseKeyResponse404, GetV1NotesByVerseVerseKeyResponse422, GetV1NotesByVerseVerseKeyResponse429, GetV1NotesByVerseVerseKeyResponse500, GetV1NotesByVerseVerseKeyResponse502, GetV1NotesByVerseVerseKeyResponse503, GetV1NotesByVerseVerseKeyResponse504]
    """

    return sync_detailed(
        verse_key=verse_key,
        client=client,
    ).parsed


async def asyncio_detailed(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        GetV1NotesByVerseVerseKeyResponse200,
        GetV1NotesByVerseVerseKeyResponse400,
        GetV1NotesByVerseVerseKeyResponse401,
        GetV1NotesByVerseVerseKeyResponse403,
        GetV1NotesByVerseVerseKeyResponse404,
        GetV1NotesByVerseVerseKeyResponse422,
        GetV1NotesByVerseVerseKeyResponse429,
        GetV1NotesByVerseVerseKeyResponse500,
        GetV1NotesByVerseVerseKeyResponse502,
        GetV1NotesByVerseVerseKeyResponse503,
        GetV1NotesByVerseVerseKeyResponse504,
    ]
]:
    """Get notes by verse

     Retrieve notes by a specific verse.

    Args:
        verse_key (str): The verse key for which notes are being requested. Example: 2:255.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesByVerseVerseKeyResponse200, GetV1NotesByVerseVerseKeyResponse400, GetV1NotesByVerseVerseKeyResponse401, GetV1NotesByVerseVerseKeyResponse403, GetV1NotesByVerseVerseKeyResponse404, GetV1NotesByVerseVerseKeyResponse422, GetV1NotesByVerseVerseKeyResponse429, GetV1NotesByVerseVerseKeyResponse500, GetV1NotesByVerseVerseKeyResponse502, GetV1NotesByVerseVerseKeyResponse503, GetV1NotesByVerseVerseKeyResponse504]]
    """

    kwargs = _get_kwargs(
        verse_key=verse_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        GetV1NotesByVerseVerseKeyResponse200,
        GetV1NotesByVerseVerseKeyResponse400,
        GetV1NotesByVerseVerseKeyResponse401,
        GetV1NotesByVerseVerseKeyResponse403,
        GetV1NotesByVerseVerseKeyResponse404,
        GetV1NotesByVerseVerseKeyResponse422,
        GetV1NotesByVerseVerseKeyResponse429,
        GetV1NotesByVerseVerseKeyResponse500,
        GetV1NotesByVerseVerseKeyResponse502,
        GetV1NotesByVerseVerseKeyResponse503,
        GetV1NotesByVerseVerseKeyResponse504,
    ]
]:
    """Get notes by verse

     Retrieve notes by a specific verse.

    Args:
        verse_key (str): The verse key for which notes are being requested. Example: 2:255.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesByVerseVerseKeyResponse200, GetV1NotesByVerseVerseKeyResponse400, GetV1NotesByVerseVerseKeyResponse401, GetV1NotesByVerseVerseKeyResponse403, GetV1NotesByVerseVerseKeyResponse404, GetV1NotesByVerseVerseKeyResponse422, GetV1NotesByVerseVerseKeyResponse429, GetV1NotesByVerseVerseKeyResponse500, GetV1NotesByVerseVerseKeyResponse502, GetV1NotesByVerseVerseKeyResponse503, GetV1NotesByVerseVerseKeyResponse504]
    """

    return (
        await asyncio_detailed(
            verse_key=verse_key,
            client=client,
        )
    ).parsed
