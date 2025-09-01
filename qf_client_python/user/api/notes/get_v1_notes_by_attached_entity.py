from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_notes_by_attached_entity_entity_type import (
    GetV1NotesByAttachedEntityEntityType,
)
from ...models.get_v1_notes_by_attached_entity_response_200 import (
    GetV1NotesByAttachedEntityResponse200,
)
from ...models.get_v1_notes_by_attached_entity_response_400 import (
    GetV1NotesByAttachedEntityResponse400,
)
from ...models.get_v1_notes_by_attached_entity_response_401 import (
    GetV1NotesByAttachedEntityResponse401,
)
from ...models.get_v1_notes_by_attached_entity_response_403 import (
    GetV1NotesByAttachedEntityResponse403,
)
from ...models.get_v1_notes_by_attached_entity_response_404 import (
    GetV1NotesByAttachedEntityResponse404,
)
from ...models.get_v1_notes_by_attached_entity_response_422 import (
    GetV1NotesByAttachedEntityResponse422,
)
from ...models.get_v1_notes_by_attached_entity_response_429 import (
    GetV1NotesByAttachedEntityResponse429,
)
from ...models.get_v1_notes_by_attached_entity_response_500 import (
    GetV1NotesByAttachedEntityResponse500,
)
from ...models.get_v1_notes_by_attached_entity_response_502 import (
    GetV1NotesByAttachedEntityResponse502,
)
from ...models.get_v1_notes_by_attached_entity_response_503 import (
    GetV1NotesByAttachedEntityResponse503,
)
from ...models.get_v1_notes_by_attached_entity_response_504 import (
    GetV1NotesByAttachedEntityResponse504,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    entity_id: str,
    entity_type: GetV1NotesByAttachedEntityEntityType,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["entityId"] = entity_id

    json_entity_type = entity_type.value
    params["entityType"] = json_entity_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notes/by-attached-entity",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1NotesByAttachedEntityResponse200,
        GetV1NotesByAttachedEntityResponse400,
        GetV1NotesByAttachedEntityResponse401,
        GetV1NotesByAttachedEntityResponse403,
        GetV1NotesByAttachedEntityResponse404,
        GetV1NotesByAttachedEntityResponse422,
        GetV1NotesByAttachedEntityResponse429,
        GetV1NotesByAttachedEntityResponse500,
        GetV1NotesByAttachedEntityResponse502,
        GetV1NotesByAttachedEntityResponse503,
        GetV1NotesByAttachedEntityResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1NotesByAttachedEntityResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1NotesByAttachedEntityResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1NotesByAttachedEntityResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1NotesByAttachedEntityResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1NotesByAttachedEntityResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1NotesByAttachedEntityResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1NotesByAttachedEntityResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1NotesByAttachedEntityResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1NotesByAttachedEntityResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1NotesByAttachedEntityResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1NotesByAttachedEntityResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1NotesByAttachedEntityResponse200,
        GetV1NotesByAttachedEntityResponse400,
        GetV1NotesByAttachedEntityResponse401,
        GetV1NotesByAttachedEntityResponse403,
        GetV1NotesByAttachedEntityResponse404,
        GetV1NotesByAttachedEntityResponse422,
        GetV1NotesByAttachedEntityResponse429,
        GetV1NotesByAttachedEntityResponse500,
        GetV1NotesByAttachedEntityResponse502,
        GetV1NotesByAttachedEntityResponse503,
        GetV1NotesByAttachedEntityResponse504,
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
    entity_id: str,
    entity_type: GetV1NotesByAttachedEntityEntityType,
) -> Response[
    Union[
        GetV1NotesByAttachedEntityResponse200,
        GetV1NotesByAttachedEntityResponse400,
        GetV1NotesByAttachedEntityResponse401,
        GetV1NotesByAttachedEntityResponse403,
        GetV1NotesByAttachedEntityResponse404,
        GetV1NotesByAttachedEntityResponse422,
        GetV1NotesByAttachedEntityResponse429,
        GetV1NotesByAttachedEntityResponse500,
        GetV1NotesByAttachedEntityResponse502,
        GetV1NotesByAttachedEntityResponse503,
        GetV1NotesByAttachedEntityResponse504,
    ]
]:
    """Get notes by attached entity

     Retrieve notes by attached entity.

    Args:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (GetV1NotesByAttachedEntityEntityType): The type of the attached entity, must
            be one of the predefined NoteEntityType values. Example: reflection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesByAttachedEntityResponse200, GetV1NotesByAttachedEntityResponse400, GetV1NotesByAttachedEntityResponse401, GetV1NotesByAttachedEntityResponse403, GetV1NotesByAttachedEntityResponse404, GetV1NotesByAttachedEntityResponse422, GetV1NotesByAttachedEntityResponse429, GetV1NotesByAttachedEntityResponse500, GetV1NotesByAttachedEntityResponse502, GetV1NotesByAttachedEntityResponse503, GetV1NotesByAttachedEntityResponse504]]
    """

    kwargs = _get_kwargs(
        entity_id=entity_id,
        entity_type=entity_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    entity_id: str,
    entity_type: GetV1NotesByAttachedEntityEntityType,
) -> Optional[
    Union[
        GetV1NotesByAttachedEntityResponse200,
        GetV1NotesByAttachedEntityResponse400,
        GetV1NotesByAttachedEntityResponse401,
        GetV1NotesByAttachedEntityResponse403,
        GetV1NotesByAttachedEntityResponse404,
        GetV1NotesByAttachedEntityResponse422,
        GetV1NotesByAttachedEntityResponse429,
        GetV1NotesByAttachedEntityResponse500,
        GetV1NotesByAttachedEntityResponse502,
        GetV1NotesByAttachedEntityResponse503,
        GetV1NotesByAttachedEntityResponse504,
    ]
]:
    """Get notes by attached entity

     Retrieve notes by attached entity.

    Args:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (GetV1NotesByAttachedEntityEntityType): The type of the attached entity, must
            be one of the predefined NoteEntityType values. Example: reflection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesByAttachedEntityResponse200, GetV1NotesByAttachedEntityResponse400, GetV1NotesByAttachedEntityResponse401, GetV1NotesByAttachedEntityResponse403, GetV1NotesByAttachedEntityResponse404, GetV1NotesByAttachedEntityResponse422, GetV1NotesByAttachedEntityResponse429, GetV1NotesByAttachedEntityResponse500, GetV1NotesByAttachedEntityResponse502, GetV1NotesByAttachedEntityResponse503, GetV1NotesByAttachedEntityResponse504]
    """

    return sync_detailed(
        client=client,
        entity_id=entity_id,
        entity_type=entity_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    entity_id: str,
    entity_type: GetV1NotesByAttachedEntityEntityType,
) -> Response[
    Union[
        GetV1NotesByAttachedEntityResponse200,
        GetV1NotesByAttachedEntityResponse400,
        GetV1NotesByAttachedEntityResponse401,
        GetV1NotesByAttachedEntityResponse403,
        GetV1NotesByAttachedEntityResponse404,
        GetV1NotesByAttachedEntityResponse422,
        GetV1NotesByAttachedEntityResponse429,
        GetV1NotesByAttachedEntityResponse500,
        GetV1NotesByAttachedEntityResponse502,
        GetV1NotesByAttachedEntityResponse503,
        GetV1NotesByAttachedEntityResponse504,
    ]
]:
    """Get notes by attached entity

     Retrieve notes by attached entity.

    Args:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (GetV1NotesByAttachedEntityEntityType): The type of the attached entity, must
            be one of the predefined NoteEntityType values. Example: reflection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesByAttachedEntityResponse200, GetV1NotesByAttachedEntityResponse400, GetV1NotesByAttachedEntityResponse401, GetV1NotesByAttachedEntityResponse403, GetV1NotesByAttachedEntityResponse404, GetV1NotesByAttachedEntityResponse422, GetV1NotesByAttachedEntityResponse429, GetV1NotesByAttachedEntityResponse500, GetV1NotesByAttachedEntityResponse502, GetV1NotesByAttachedEntityResponse503, GetV1NotesByAttachedEntityResponse504]]
    """

    kwargs = _get_kwargs(
        entity_id=entity_id,
        entity_type=entity_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    entity_id: str,
    entity_type: GetV1NotesByAttachedEntityEntityType,
) -> Optional[
    Union[
        GetV1NotesByAttachedEntityResponse200,
        GetV1NotesByAttachedEntityResponse400,
        GetV1NotesByAttachedEntityResponse401,
        GetV1NotesByAttachedEntityResponse403,
        GetV1NotesByAttachedEntityResponse404,
        GetV1NotesByAttachedEntityResponse422,
        GetV1NotesByAttachedEntityResponse429,
        GetV1NotesByAttachedEntityResponse500,
        GetV1NotesByAttachedEntityResponse502,
        GetV1NotesByAttachedEntityResponse503,
        GetV1NotesByAttachedEntityResponse504,
    ]
]:
    """Get notes by attached entity

     Retrieve notes by attached entity.

    Args:
        entity_id (str): The unique identifier for the attached entity. Example: entity123.
        entity_type (GetV1NotesByAttachedEntityEntityType): The type of the attached entity, must
            be one of the predefined NoteEntityType values. Example: reflection.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesByAttachedEntityResponse200, GetV1NotesByAttachedEntityResponse400, GetV1NotesByAttachedEntityResponse401, GetV1NotesByAttachedEntityResponse403, GetV1NotesByAttachedEntityResponse404, GetV1NotesByAttachedEntityResponse422, GetV1NotesByAttachedEntityResponse429, GetV1NotesByAttachedEntityResponse500, GetV1NotesByAttachedEntityResponse502, GetV1NotesByAttachedEntityResponse503, GetV1NotesByAttachedEntityResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            entity_id=entity_id,
            entity_type=entity_type,
        )
    ).parsed
