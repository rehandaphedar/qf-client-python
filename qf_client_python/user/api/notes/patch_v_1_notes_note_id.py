from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.patch_v1_notes_note_id_body import PatchV1NotesNoteIdBody
from ...models.patch_v1_notes_note_id_response_200 import PatchV1NotesNoteIdResponse200
from ...models.patch_v1_notes_note_id_response_400 import PatchV1NotesNoteIdResponse400
from ...models.patch_v1_notes_note_id_response_401 import PatchV1NotesNoteIdResponse401
from ...models.patch_v1_notes_note_id_response_403 import PatchV1NotesNoteIdResponse403
from ...models.patch_v1_notes_note_id_response_404 import PatchV1NotesNoteIdResponse404
from ...models.patch_v1_notes_note_id_response_422 import PatchV1NotesNoteIdResponse422
from ...models.patch_v1_notes_note_id_response_429 import PatchV1NotesNoteIdResponse429
from ...models.patch_v1_notes_note_id_response_500 import PatchV1NotesNoteIdResponse500
from ...models.patch_v1_notes_note_id_response_502 import PatchV1NotesNoteIdResponse502
from ...models.patch_v1_notes_note_id_response_503 import PatchV1NotesNoteIdResponse503
from ...models.patch_v1_notes_note_id_response_504 import PatchV1NotesNoteIdResponse504
from ...types import Response


def _get_kwargs(
    note_id: str,
    *,
    body: PatchV1NotesNoteIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/notes/{note_id}".format(
            note_id=note_id,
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
        PatchV1NotesNoteIdResponse200,
        PatchV1NotesNoteIdResponse400,
        PatchV1NotesNoteIdResponse401,
        PatchV1NotesNoteIdResponse403,
        PatchV1NotesNoteIdResponse404,
        PatchV1NotesNoteIdResponse422,
        PatchV1NotesNoteIdResponse429,
        PatchV1NotesNoteIdResponse500,
        PatchV1NotesNoteIdResponse502,
        PatchV1NotesNoteIdResponse503,
        PatchV1NotesNoteIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PatchV1NotesNoteIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PatchV1NotesNoteIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PatchV1NotesNoteIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PatchV1NotesNoteIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PatchV1NotesNoteIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PatchV1NotesNoteIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PatchV1NotesNoteIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PatchV1NotesNoteIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PatchV1NotesNoteIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PatchV1NotesNoteIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PatchV1NotesNoteIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PatchV1NotesNoteIdResponse200,
        PatchV1NotesNoteIdResponse400,
        PatchV1NotesNoteIdResponse401,
        PatchV1NotesNoteIdResponse403,
        PatchV1NotesNoteIdResponse404,
        PatchV1NotesNoteIdResponse422,
        PatchV1NotesNoteIdResponse429,
        PatchV1NotesNoteIdResponse500,
        PatchV1NotesNoteIdResponse502,
        PatchV1NotesNoteIdResponse503,
        PatchV1NotesNoteIdResponse504,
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
    body: PatchV1NotesNoteIdBody,
) -> Response[
    Union[
        PatchV1NotesNoteIdResponse200,
        PatchV1NotesNoteIdResponse400,
        PatchV1NotesNoteIdResponse401,
        PatchV1NotesNoteIdResponse403,
        PatchV1NotesNoteIdResponse404,
        PatchV1NotesNoteIdResponse422,
        PatchV1NotesNoteIdResponse429,
        PatchV1NotesNoteIdResponse500,
        PatchV1NotesNoteIdResponse502,
        PatchV1NotesNoteIdResponse503,
        PatchV1NotesNoteIdResponse504,
    ]
]:
    """Update note by ID

     Update a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PatchV1NotesNoteIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PatchV1NotesNoteIdResponse200, PatchV1NotesNoteIdResponse400, PatchV1NotesNoteIdResponse401, PatchV1NotesNoteIdResponse403, PatchV1NotesNoteIdResponse404, PatchV1NotesNoteIdResponse422, PatchV1NotesNoteIdResponse429, PatchV1NotesNoteIdResponse500, PatchV1NotesNoteIdResponse502, PatchV1NotesNoteIdResponse503, PatchV1NotesNoteIdResponse504]]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PatchV1NotesNoteIdBody,
) -> Optional[
    Union[
        PatchV1NotesNoteIdResponse200,
        PatchV1NotesNoteIdResponse400,
        PatchV1NotesNoteIdResponse401,
        PatchV1NotesNoteIdResponse403,
        PatchV1NotesNoteIdResponse404,
        PatchV1NotesNoteIdResponse422,
        PatchV1NotesNoteIdResponse429,
        PatchV1NotesNoteIdResponse500,
        PatchV1NotesNoteIdResponse502,
        PatchV1NotesNoteIdResponse503,
        PatchV1NotesNoteIdResponse504,
    ]
]:
    """Update note by ID

     Update a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PatchV1NotesNoteIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PatchV1NotesNoteIdResponse200, PatchV1NotesNoteIdResponse400, PatchV1NotesNoteIdResponse401, PatchV1NotesNoteIdResponse403, PatchV1NotesNoteIdResponse404, PatchV1NotesNoteIdResponse422, PatchV1NotesNoteIdResponse429, PatchV1NotesNoteIdResponse500, PatchV1NotesNoteIdResponse502, PatchV1NotesNoteIdResponse503, PatchV1NotesNoteIdResponse504]
    """

    return sync_detailed(
        note_id=note_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PatchV1NotesNoteIdBody,
) -> Response[
    Union[
        PatchV1NotesNoteIdResponse200,
        PatchV1NotesNoteIdResponse400,
        PatchV1NotesNoteIdResponse401,
        PatchV1NotesNoteIdResponse403,
        PatchV1NotesNoteIdResponse404,
        PatchV1NotesNoteIdResponse422,
        PatchV1NotesNoteIdResponse429,
        PatchV1NotesNoteIdResponse500,
        PatchV1NotesNoteIdResponse502,
        PatchV1NotesNoteIdResponse503,
        PatchV1NotesNoteIdResponse504,
    ]
]:
    """Update note by ID

     Update a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PatchV1NotesNoteIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PatchV1NotesNoteIdResponse200, PatchV1NotesNoteIdResponse400, PatchV1NotesNoteIdResponse401, PatchV1NotesNoteIdResponse403, PatchV1NotesNoteIdResponse404, PatchV1NotesNoteIdResponse422, PatchV1NotesNoteIdResponse429, PatchV1NotesNoteIdResponse500, PatchV1NotesNoteIdResponse502, PatchV1NotesNoteIdResponse503, PatchV1NotesNoteIdResponse504]]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PatchV1NotesNoteIdBody,
) -> Optional[
    Union[
        PatchV1NotesNoteIdResponse200,
        PatchV1NotesNoteIdResponse400,
        PatchV1NotesNoteIdResponse401,
        PatchV1NotesNoteIdResponse403,
        PatchV1NotesNoteIdResponse404,
        PatchV1NotesNoteIdResponse422,
        PatchV1NotesNoteIdResponse429,
        PatchV1NotesNoteIdResponse500,
        PatchV1NotesNoteIdResponse502,
        PatchV1NotesNoteIdResponse503,
        PatchV1NotesNoteIdResponse504,
    ]
]:
    """Update note by ID

     Update a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PatchV1NotesNoteIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PatchV1NotesNoteIdResponse200, PatchV1NotesNoteIdResponse400, PatchV1NotesNoteIdResponse401, PatchV1NotesNoteIdResponse403, PatchV1NotesNoteIdResponse404, PatchV1NotesNoteIdResponse422, PatchV1NotesNoteIdResponse429, PatchV1NotesNoteIdResponse500, PatchV1NotesNoteIdResponse502, PatchV1NotesNoteIdResponse503, PatchV1NotesNoteIdResponse504]
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            body=body,
        )
    ).parsed
