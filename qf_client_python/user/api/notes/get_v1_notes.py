from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_notes_response_200 import GetV1NotesResponse200
from ...models.get_v1_notes_response_400 import GetV1NotesResponse400
from ...models.get_v1_notes_response_401 import GetV1NotesResponse401
from ...models.get_v1_notes_response_403 import GetV1NotesResponse403
from ...models.get_v1_notes_response_404 import GetV1NotesResponse404
from ...models.get_v1_notes_response_422 import GetV1NotesResponse422
from ...models.get_v1_notes_response_429 import GetV1NotesResponse429
from ...models.get_v1_notes_response_500 import GetV1NotesResponse500
from ...models.get_v1_notes_response_502 import GetV1NotesResponse502
from ...models.get_v1_notes_response_503 import GetV1NotesResponse503
from ...models.get_v1_notes_response_504 import GetV1NotesResponse504
from ...models.get_v1_notes_sort_by import GetV1NotesSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, float] = 20.0,
    sort_by: Union[Unset, GetV1NotesSortBy] = GetV1NotesSortBy.NEWEST,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["limit"] = limit

    json_sort_by: Union[Unset, str] = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sortBy"] = json_sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notes/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1NotesResponse200,
        GetV1NotesResponse400,
        GetV1NotesResponse401,
        GetV1NotesResponse403,
        GetV1NotesResponse404,
        GetV1NotesResponse422,
        GetV1NotesResponse429,
        GetV1NotesResponse500,
        GetV1NotesResponse502,
        GetV1NotesResponse503,
        GetV1NotesResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1NotesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1NotesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1NotesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1NotesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1NotesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1NotesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1NotesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1NotesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1NotesResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1NotesResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1NotesResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1NotesResponse200,
        GetV1NotesResponse400,
        GetV1NotesResponse401,
        GetV1NotesResponse403,
        GetV1NotesResponse404,
        GetV1NotesResponse422,
        GetV1NotesResponse429,
        GetV1NotesResponse500,
        GetV1NotesResponse502,
        GetV1NotesResponse503,
        GetV1NotesResponse504,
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
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, float] = 20.0,
    sort_by: Union[Unset, GetV1NotesSortBy] = GetV1NotesSortBy.NEWEST,
) -> Response[
    Union[
        GetV1NotesResponse200,
        GetV1NotesResponse400,
        GetV1NotesResponse401,
        GetV1NotesResponse403,
        GetV1NotesResponse404,
        GetV1NotesResponse422,
        GetV1NotesResponse429,
        GetV1NotesResponse500,
        GetV1NotesResponse502,
        GetV1NotesResponse503,
        GetV1NotesResponse504,
    ]
]:
    """Get all notes

     List notes owned by the user. This API contains pagination. Read more about
    [pagination](/#pagination)

    Args:
        cursor (Union[Unset, str]): A cursor for pagination, used to fetch the next set of
            results. Example: cursor123.
        limit (Union[Unset, float]): The maximum number of notes to return, defaults to 20.
            Default: 20.0. Example: 20.
        sort_by (Union[Unset, GetV1NotesSortBy]): The sorting order of the notes, defaults to
            newest first. Default: GetV1NotesSortBy.NEWEST. Example: newest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesResponse200, GetV1NotesResponse400, GetV1NotesResponse401, GetV1NotesResponse403, GetV1NotesResponse404, GetV1NotesResponse422, GetV1NotesResponse429, GetV1NotesResponse500, GetV1NotesResponse502, GetV1NotesResponse503, GetV1NotesResponse504]]
    """

    kwargs = _get_kwargs(
        cursor=cursor,
        limit=limit,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, float] = 20.0,
    sort_by: Union[Unset, GetV1NotesSortBy] = GetV1NotesSortBy.NEWEST,
) -> Optional[
    Union[
        GetV1NotesResponse200,
        GetV1NotesResponse400,
        GetV1NotesResponse401,
        GetV1NotesResponse403,
        GetV1NotesResponse404,
        GetV1NotesResponse422,
        GetV1NotesResponse429,
        GetV1NotesResponse500,
        GetV1NotesResponse502,
        GetV1NotesResponse503,
        GetV1NotesResponse504,
    ]
]:
    """Get all notes

     List notes owned by the user. This API contains pagination. Read more about
    [pagination](/#pagination)

    Args:
        cursor (Union[Unset, str]): A cursor for pagination, used to fetch the next set of
            results. Example: cursor123.
        limit (Union[Unset, float]): The maximum number of notes to return, defaults to 20.
            Default: 20.0. Example: 20.
        sort_by (Union[Unset, GetV1NotesSortBy]): The sorting order of the notes, defaults to
            newest first. Default: GetV1NotesSortBy.NEWEST. Example: newest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesResponse200, GetV1NotesResponse400, GetV1NotesResponse401, GetV1NotesResponse403, GetV1NotesResponse404, GetV1NotesResponse422, GetV1NotesResponse429, GetV1NotesResponse500, GetV1NotesResponse502, GetV1NotesResponse503, GetV1NotesResponse504]
    """

    return sync_detailed(
        client=client,
        cursor=cursor,
        limit=limit,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, float] = 20.0,
    sort_by: Union[Unset, GetV1NotesSortBy] = GetV1NotesSortBy.NEWEST,
) -> Response[
    Union[
        GetV1NotesResponse200,
        GetV1NotesResponse400,
        GetV1NotesResponse401,
        GetV1NotesResponse403,
        GetV1NotesResponse404,
        GetV1NotesResponse422,
        GetV1NotesResponse429,
        GetV1NotesResponse500,
        GetV1NotesResponse502,
        GetV1NotesResponse503,
        GetV1NotesResponse504,
    ]
]:
    """Get all notes

     List notes owned by the user. This API contains pagination. Read more about
    [pagination](/#pagination)

    Args:
        cursor (Union[Unset, str]): A cursor for pagination, used to fetch the next set of
            results. Example: cursor123.
        limit (Union[Unset, float]): The maximum number of notes to return, defaults to 20.
            Default: 20.0. Example: 20.
        sort_by (Union[Unset, GetV1NotesSortBy]): The sorting order of the notes, defaults to
            newest first. Default: GetV1NotesSortBy.NEWEST. Example: newest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesResponse200, GetV1NotesResponse400, GetV1NotesResponse401, GetV1NotesResponse403, GetV1NotesResponse404, GetV1NotesResponse422, GetV1NotesResponse429, GetV1NotesResponse500, GetV1NotesResponse502, GetV1NotesResponse503, GetV1NotesResponse504]]
    """

    kwargs = _get_kwargs(
        cursor=cursor,
        limit=limit,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, float] = 20.0,
    sort_by: Union[Unset, GetV1NotesSortBy] = GetV1NotesSortBy.NEWEST,
) -> Optional[
    Union[
        GetV1NotesResponse200,
        GetV1NotesResponse400,
        GetV1NotesResponse401,
        GetV1NotesResponse403,
        GetV1NotesResponse404,
        GetV1NotesResponse422,
        GetV1NotesResponse429,
        GetV1NotesResponse500,
        GetV1NotesResponse502,
        GetV1NotesResponse503,
        GetV1NotesResponse504,
    ]
]:
    """Get all notes

     List notes owned by the user. This API contains pagination. Read more about
    [pagination](/#pagination)

    Args:
        cursor (Union[Unset, str]): A cursor for pagination, used to fetch the next set of
            results. Example: cursor123.
        limit (Union[Unset, float]): The maximum number of notes to return, defaults to 20.
            Default: 20.0. Example: 20.
        sort_by (Union[Unset, GetV1NotesSortBy]): The sorting order of the notes, defaults to
            newest first. Default: GetV1NotesSortBy.NEWEST. Example: newest.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesResponse200, GetV1NotesResponse400, GetV1NotesResponse401, GetV1NotesResponse403, GetV1NotesResponse404, GetV1NotesResponse422, GetV1NotesResponse429, GetV1NotesResponse500, GetV1NotesResponse502, GetV1NotesResponse503, GetV1NotesResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            cursor=cursor,
            limit=limit,
            sort_by=sort_by,
        )
    ).parsed
