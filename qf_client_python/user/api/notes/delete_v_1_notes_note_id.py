from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_v1_notes_note_id_response_200 import (
    DeleteV1NotesNoteIdResponse200,
)
from ...models.delete_v1_notes_note_id_response_400 import (
    DeleteV1NotesNoteIdResponse400,
)
from ...models.delete_v1_notes_note_id_response_401 import (
    DeleteV1NotesNoteIdResponse401,
)
from ...models.delete_v1_notes_note_id_response_403 import (
    DeleteV1NotesNoteIdResponse403,
)
from ...models.delete_v1_notes_note_id_response_404 import (
    DeleteV1NotesNoteIdResponse404,
)
from ...models.delete_v1_notes_note_id_response_422 import (
    DeleteV1NotesNoteIdResponse422,
)
from ...models.delete_v1_notes_note_id_response_429 import (
    DeleteV1NotesNoteIdResponse429,
)
from ...models.delete_v1_notes_note_id_response_500 import (
    DeleteV1NotesNoteIdResponse500,
)
from ...models.delete_v1_notes_note_id_response_502 import (
    DeleteV1NotesNoteIdResponse502,
)
from ...models.delete_v1_notes_note_id_response_503 import (
    DeleteV1NotesNoteIdResponse503,
)
from ...models.delete_v1_notes_note_id_response_504 import (
    DeleteV1NotesNoteIdResponse504,
)
from ...types import Response


def _get_kwargs(
    note_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/notes/{note_id}".format(
            note_id=note_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        DeleteV1NotesNoteIdResponse200,
        DeleteV1NotesNoteIdResponse400,
        DeleteV1NotesNoteIdResponse401,
        DeleteV1NotesNoteIdResponse403,
        DeleteV1NotesNoteIdResponse404,
        DeleteV1NotesNoteIdResponse422,
        DeleteV1NotesNoteIdResponse429,
        DeleteV1NotesNoteIdResponse500,
        DeleteV1NotesNoteIdResponse502,
        DeleteV1NotesNoteIdResponse503,
        DeleteV1NotesNoteIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = DeleteV1NotesNoteIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteV1NotesNoteIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteV1NotesNoteIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteV1NotesNoteIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteV1NotesNoteIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = DeleteV1NotesNoteIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = DeleteV1NotesNoteIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteV1NotesNoteIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = DeleteV1NotesNoteIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = DeleteV1NotesNoteIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = DeleteV1NotesNoteIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        DeleteV1NotesNoteIdResponse200,
        DeleteV1NotesNoteIdResponse400,
        DeleteV1NotesNoteIdResponse401,
        DeleteV1NotesNoteIdResponse403,
        DeleteV1NotesNoteIdResponse404,
        DeleteV1NotesNoteIdResponse422,
        DeleteV1NotesNoteIdResponse429,
        DeleteV1NotesNoteIdResponse500,
        DeleteV1NotesNoteIdResponse502,
        DeleteV1NotesNoteIdResponse503,
        DeleteV1NotesNoteIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1NotesNoteIdResponse200,
        DeleteV1NotesNoteIdResponse400,
        DeleteV1NotesNoteIdResponse401,
        DeleteV1NotesNoteIdResponse403,
        DeleteV1NotesNoteIdResponse404,
        DeleteV1NotesNoteIdResponse422,
        DeleteV1NotesNoteIdResponse429,
        DeleteV1NotesNoteIdResponse500,
        DeleteV1NotesNoteIdResponse502,
        DeleteV1NotesNoteIdResponse503,
        DeleteV1NotesNoteIdResponse504,
    ]
]:
    """Delete note by ID

     Delete a note by its ID.

    Args:
        note_id (str): The ID of the note to delete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1NotesNoteIdResponse200, DeleteV1NotesNoteIdResponse400, DeleteV1NotesNoteIdResponse401, DeleteV1NotesNoteIdResponse403, DeleteV1NotesNoteIdResponse404, DeleteV1NotesNoteIdResponse422, DeleteV1NotesNoteIdResponse429, DeleteV1NotesNoteIdResponse500, DeleteV1NotesNoteIdResponse502, DeleteV1NotesNoteIdResponse503, DeleteV1NotesNoteIdResponse504]]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1NotesNoteIdResponse200,
        DeleteV1NotesNoteIdResponse400,
        DeleteV1NotesNoteIdResponse401,
        DeleteV1NotesNoteIdResponse403,
        DeleteV1NotesNoteIdResponse404,
        DeleteV1NotesNoteIdResponse422,
        DeleteV1NotesNoteIdResponse429,
        DeleteV1NotesNoteIdResponse500,
        DeleteV1NotesNoteIdResponse502,
        DeleteV1NotesNoteIdResponse503,
        DeleteV1NotesNoteIdResponse504,
    ]
]:
    """Delete note by ID

     Delete a note by its ID.

    Args:
        note_id (str): The ID of the note to delete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1NotesNoteIdResponse200, DeleteV1NotesNoteIdResponse400, DeleteV1NotesNoteIdResponse401, DeleteV1NotesNoteIdResponse403, DeleteV1NotesNoteIdResponse404, DeleteV1NotesNoteIdResponse422, DeleteV1NotesNoteIdResponse429, DeleteV1NotesNoteIdResponse500, DeleteV1NotesNoteIdResponse502, DeleteV1NotesNoteIdResponse503, DeleteV1NotesNoteIdResponse504]
    """

    return sync_detailed(
        note_id=note_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1NotesNoteIdResponse200,
        DeleteV1NotesNoteIdResponse400,
        DeleteV1NotesNoteIdResponse401,
        DeleteV1NotesNoteIdResponse403,
        DeleteV1NotesNoteIdResponse404,
        DeleteV1NotesNoteIdResponse422,
        DeleteV1NotesNoteIdResponse429,
        DeleteV1NotesNoteIdResponse500,
        DeleteV1NotesNoteIdResponse502,
        DeleteV1NotesNoteIdResponse503,
        DeleteV1NotesNoteIdResponse504,
    ]
]:
    """Delete note by ID

     Delete a note by its ID.

    Args:
        note_id (str): The ID of the note to delete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1NotesNoteIdResponse200, DeleteV1NotesNoteIdResponse400, DeleteV1NotesNoteIdResponse401, DeleteV1NotesNoteIdResponse403, DeleteV1NotesNoteIdResponse404, DeleteV1NotesNoteIdResponse422, DeleteV1NotesNoteIdResponse429, DeleteV1NotesNoteIdResponse500, DeleteV1NotesNoteIdResponse502, DeleteV1NotesNoteIdResponse503, DeleteV1NotesNoteIdResponse504]]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1NotesNoteIdResponse200,
        DeleteV1NotesNoteIdResponse400,
        DeleteV1NotesNoteIdResponse401,
        DeleteV1NotesNoteIdResponse403,
        DeleteV1NotesNoteIdResponse404,
        DeleteV1NotesNoteIdResponse422,
        DeleteV1NotesNoteIdResponse429,
        DeleteV1NotesNoteIdResponse500,
        DeleteV1NotesNoteIdResponse502,
        DeleteV1NotesNoteIdResponse503,
        DeleteV1NotesNoteIdResponse504,
    ]
]:
    """Delete note by ID

     Delete a note by its ID.

    Args:
        note_id (str): The ID of the note to delete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1NotesNoteIdResponse200, DeleteV1NotesNoteIdResponse400, DeleteV1NotesNoteIdResponse401, DeleteV1NotesNoteIdResponse403, DeleteV1NotesNoteIdResponse404, DeleteV1NotesNoteIdResponse422, DeleteV1NotesNoteIdResponse429, DeleteV1NotesNoteIdResponse500, DeleteV1NotesNoteIdResponse502, DeleteV1NotesNoteIdResponse503, DeleteV1NotesNoteIdResponse504]
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
        )
    ).parsed
