from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_notes_note_id_response_200 import GetV1NotesNoteIdResponse200
from ...models.get_v1_notes_note_id_response_400 import GetV1NotesNoteIdResponse400
from ...models.get_v1_notes_note_id_response_401 import GetV1NotesNoteIdResponse401
from ...models.get_v1_notes_note_id_response_403 import GetV1NotesNoteIdResponse403
from ...models.get_v1_notes_note_id_response_404 import GetV1NotesNoteIdResponse404
from ...models.get_v1_notes_note_id_response_422 import GetV1NotesNoteIdResponse422
from ...models.get_v1_notes_note_id_response_429 import GetV1NotesNoteIdResponse429
from ...models.get_v1_notes_note_id_response_500 import GetV1NotesNoteIdResponse500
from ...models.get_v1_notes_note_id_response_502 import GetV1NotesNoteIdResponse502
from ...models.get_v1_notes_note_id_response_503 import GetV1NotesNoteIdResponse503
from ...models.get_v1_notes_note_id_response_504 import GetV1NotesNoteIdResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    note_id: str,
    *,
    with_attached_entities: Union[Unset, bool] = True,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["withAttachedEntities"] = with_attached_entities

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notes/{note_id}".format(
            note_id=note_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1NotesNoteIdResponse200,
        GetV1NotesNoteIdResponse400,
        GetV1NotesNoteIdResponse401,
        GetV1NotesNoteIdResponse403,
        GetV1NotesNoteIdResponse404,
        GetV1NotesNoteIdResponse422,
        GetV1NotesNoteIdResponse429,
        GetV1NotesNoteIdResponse500,
        GetV1NotesNoteIdResponse502,
        GetV1NotesNoteIdResponse503,
        GetV1NotesNoteIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1NotesNoteIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1NotesNoteIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1NotesNoteIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1NotesNoteIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1NotesNoteIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1NotesNoteIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1NotesNoteIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1NotesNoteIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1NotesNoteIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1NotesNoteIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1NotesNoteIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1NotesNoteIdResponse200,
        GetV1NotesNoteIdResponse400,
        GetV1NotesNoteIdResponse401,
        GetV1NotesNoteIdResponse403,
        GetV1NotesNoteIdResponse404,
        GetV1NotesNoteIdResponse422,
        GetV1NotesNoteIdResponse429,
        GetV1NotesNoteIdResponse500,
        GetV1NotesNoteIdResponse502,
        GetV1NotesNoteIdResponse503,
        GetV1NotesNoteIdResponse504,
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
    with_attached_entities: Union[Unset, bool] = True,
) -> Response[
    Union[
        GetV1NotesNoteIdResponse200,
        GetV1NotesNoteIdResponse400,
        GetV1NotesNoteIdResponse401,
        GetV1NotesNoteIdResponse403,
        GetV1NotesNoteIdResponse404,
        GetV1NotesNoteIdResponse422,
        GetV1NotesNoteIdResponse429,
        GetV1NotesNoteIdResponse500,
        GetV1NotesNoteIdResponse502,
        GetV1NotesNoteIdResponse503,
        GetV1NotesNoteIdResponse504,
    ]
]:
    """Get note by ID

     Retrieve a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        with_attached_entities (Union[Unset, bool]): Specifies whether to include attached
            entities in the response, defaults to true. Default: True. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesNoteIdResponse200, GetV1NotesNoteIdResponse400, GetV1NotesNoteIdResponse401, GetV1NotesNoteIdResponse403, GetV1NotesNoteIdResponse404, GetV1NotesNoteIdResponse422, GetV1NotesNoteIdResponse429, GetV1NotesNoteIdResponse500, GetV1NotesNoteIdResponse502, GetV1NotesNoteIdResponse503, GetV1NotesNoteIdResponse504]]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        with_attached_entities=with_attached_entities,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    with_attached_entities: Union[Unset, bool] = True,
) -> Optional[
    Union[
        GetV1NotesNoteIdResponse200,
        GetV1NotesNoteIdResponse400,
        GetV1NotesNoteIdResponse401,
        GetV1NotesNoteIdResponse403,
        GetV1NotesNoteIdResponse404,
        GetV1NotesNoteIdResponse422,
        GetV1NotesNoteIdResponse429,
        GetV1NotesNoteIdResponse500,
        GetV1NotesNoteIdResponse502,
        GetV1NotesNoteIdResponse503,
        GetV1NotesNoteIdResponse504,
    ]
]:
    """Get note by ID

     Retrieve a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        with_attached_entities (Union[Unset, bool]): Specifies whether to include attached
            entities in the response, defaults to true. Default: True. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesNoteIdResponse200, GetV1NotesNoteIdResponse400, GetV1NotesNoteIdResponse401, GetV1NotesNoteIdResponse403, GetV1NotesNoteIdResponse404, GetV1NotesNoteIdResponse422, GetV1NotesNoteIdResponse429, GetV1NotesNoteIdResponse500, GetV1NotesNoteIdResponse502, GetV1NotesNoteIdResponse503, GetV1NotesNoteIdResponse504]
    """

    return sync_detailed(
        note_id=note_id,
        client=client,
        with_attached_entities=with_attached_entities,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    with_attached_entities: Union[Unset, bool] = True,
) -> Response[
    Union[
        GetV1NotesNoteIdResponse200,
        GetV1NotesNoteIdResponse400,
        GetV1NotesNoteIdResponse401,
        GetV1NotesNoteIdResponse403,
        GetV1NotesNoteIdResponse404,
        GetV1NotesNoteIdResponse422,
        GetV1NotesNoteIdResponse429,
        GetV1NotesNoteIdResponse500,
        GetV1NotesNoteIdResponse502,
        GetV1NotesNoteIdResponse503,
        GetV1NotesNoteIdResponse504,
    ]
]:
    """Get note by ID

     Retrieve a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        with_attached_entities (Union[Unset, bool]): Specifies whether to include attached
            entities in the response, defaults to true. Default: True. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesNoteIdResponse200, GetV1NotesNoteIdResponse400, GetV1NotesNoteIdResponse401, GetV1NotesNoteIdResponse403, GetV1NotesNoteIdResponse404, GetV1NotesNoteIdResponse422, GetV1NotesNoteIdResponse429, GetV1NotesNoteIdResponse500, GetV1NotesNoteIdResponse502, GetV1NotesNoteIdResponse503, GetV1NotesNoteIdResponse504]]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        with_attached_entities=with_attached_entities,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    with_attached_entities: Union[Unset, bool] = True,
) -> Optional[
    Union[
        GetV1NotesNoteIdResponse200,
        GetV1NotesNoteIdResponse400,
        GetV1NotesNoteIdResponse401,
        GetV1NotesNoteIdResponse403,
        GetV1NotesNoteIdResponse404,
        GetV1NotesNoteIdResponse422,
        GetV1NotesNoteIdResponse429,
        GetV1NotesNoteIdResponse500,
        GetV1NotesNoteIdResponse502,
        GetV1NotesNoteIdResponse503,
        GetV1NotesNoteIdResponse504,
    ]
]:
    """Get note by ID

     Retrieve a note by its ID.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        with_attached_entities (Union[Unset, bool]): Specifies whether to include attached
            entities in the response, defaults to true. Default: True. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesNoteIdResponse200, GetV1NotesNoteIdResponse400, GetV1NotesNoteIdResponse401, GetV1NotesNoteIdResponse403, GetV1NotesNoteIdResponse404, GetV1NotesNoteIdResponse422, GetV1NotesNoteIdResponse429, GetV1NotesNoteIdResponse500, GetV1NotesNoteIdResponse502, GetV1NotesNoteIdResponse503, GetV1NotesNoteIdResponse504]
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            with_attached_entities=with_attached_entities,
        )
    ).parsed
