from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_notes_note_id_publish_body import PostV1NotesNoteIdPublishBody
from ...models.post_v1_notes_note_id_publish_response_200 import (
    PostV1NotesNoteIdPublishResponse200,
)
from ...models.post_v1_notes_note_id_publish_response_400 import (
    PostV1NotesNoteIdPublishResponse400,
)
from ...models.post_v1_notes_note_id_publish_response_401 import (
    PostV1NotesNoteIdPublishResponse401,
)
from ...models.post_v1_notes_note_id_publish_response_403 import (
    PostV1NotesNoteIdPublishResponse403,
)
from ...models.post_v1_notes_note_id_publish_response_404 import (
    PostV1NotesNoteIdPublishResponse404,
)
from ...models.post_v1_notes_note_id_publish_response_422 import (
    PostV1NotesNoteIdPublishResponse422,
)
from ...models.post_v1_notes_note_id_publish_response_429 import (
    PostV1NotesNoteIdPublishResponse429,
)
from ...models.post_v1_notes_note_id_publish_response_500 import (
    PostV1NotesNoteIdPublishResponse500,
)
from ...models.post_v1_notes_note_id_publish_response_502 import (
    PostV1NotesNoteIdPublishResponse502,
)
from ...models.post_v1_notes_note_id_publish_response_503 import (
    PostV1NotesNoteIdPublishResponse503,
)
from ...models.post_v1_notes_note_id_publish_response_504 import (
    PostV1NotesNoteIdPublishResponse504,
)
from ...types import Response


def _get_kwargs(
    note_id: str,
    *,
    body: PostV1NotesNoteIdPublishBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/notes/{note_id}/publish".format(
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
        PostV1NotesNoteIdPublishResponse200,
        PostV1NotesNoteIdPublishResponse400,
        PostV1NotesNoteIdPublishResponse401,
        PostV1NotesNoteIdPublishResponse403,
        PostV1NotesNoteIdPublishResponse404,
        PostV1NotesNoteIdPublishResponse422,
        PostV1NotesNoteIdPublishResponse429,
        PostV1NotesNoteIdPublishResponse500,
        PostV1NotesNoteIdPublishResponse502,
        PostV1NotesNoteIdPublishResponse503,
        PostV1NotesNoteIdPublishResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1NotesNoteIdPublishResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1NotesNoteIdPublishResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1NotesNoteIdPublishResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1NotesNoteIdPublishResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1NotesNoteIdPublishResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1NotesNoteIdPublishResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1NotesNoteIdPublishResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1NotesNoteIdPublishResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1NotesNoteIdPublishResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1NotesNoteIdPublishResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1NotesNoteIdPublishResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1NotesNoteIdPublishResponse200,
        PostV1NotesNoteIdPublishResponse400,
        PostV1NotesNoteIdPublishResponse401,
        PostV1NotesNoteIdPublishResponse403,
        PostV1NotesNoteIdPublishResponse404,
        PostV1NotesNoteIdPublishResponse422,
        PostV1NotesNoteIdPublishResponse429,
        PostV1NotesNoteIdPublishResponse500,
        PostV1NotesNoteIdPublishResponse502,
        PostV1NotesNoteIdPublishResponse503,
        PostV1NotesNoteIdPublishResponse504,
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
    body: PostV1NotesNoteIdPublishBody,
) -> Response[
    Union[
        PostV1NotesNoteIdPublishResponse200,
        PostV1NotesNoteIdPublishResponse400,
        PostV1NotesNoteIdPublishResponse401,
        PostV1NotesNoteIdPublishResponse403,
        PostV1NotesNoteIdPublishResponse404,
        PostV1NotesNoteIdPublishResponse422,
        PostV1NotesNoteIdPublishResponse429,
        PostV1NotesNoteIdPublishResponse500,
        PostV1NotesNoteIdPublishResponse502,
        PostV1NotesNoteIdPublishResponse503,
        PostV1NotesNoteIdPublishResponse504,
    ]
]:
    """Publish note

     Publish a note to QR.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PostV1NotesNoteIdPublishBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1NotesNoteIdPublishResponse200, PostV1NotesNoteIdPublishResponse400, PostV1NotesNoteIdPublishResponse401, PostV1NotesNoteIdPublishResponse403, PostV1NotesNoteIdPublishResponse404, PostV1NotesNoteIdPublishResponse422, PostV1NotesNoteIdPublishResponse429, PostV1NotesNoteIdPublishResponse500, PostV1NotesNoteIdPublishResponse502, PostV1NotesNoteIdPublishResponse503, PostV1NotesNoteIdPublishResponse504]]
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
    body: PostV1NotesNoteIdPublishBody,
) -> Optional[
    Union[
        PostV1NotesNoteIdPublishResponse200,
        PostV1NotesNoteIdPublishResponse400,
        PostV1NotesNoteIdPublishResponse401,
        PostV1NotesNoteIdPublishResponse403,
        PostV1NotesNoteIdPublishResponse404,
        PostV1NotesNoteIdPublishResponse422,
        PostV1NotesNoteIdPublishResponse429,
        PostV1NotesNoteIdPublishResponse500,
        PostV1NotesNoteIdPublishResponse502,
        PostV1NotesNoteIdPublishResponse503,
        PostV1NotesNoteIdPublishResponse504,
    ]
]:
    """Publish note

     Publish a note to QR.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PostV1NotesNoteIdPublishBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1NotesNoteIdPublishResponse200, PostV1NotesNoteIdPublishResponse400, PostV1NotesNoteIdPublishResponse401, PostV1NotesNoteIdPublishResponse403, PostV1NotesNoteIdPublishResponse404, PostV1NotesNoteIdPublishResponse422, PostV1NotesNoteIdPublishResponse429, PostV1NotesNoteIdPublishResponse500, PostV1NotesNoteIdPublishResponse502, PostV1NotesNoteIdPublishResponse503, PostV1NotesNoteIdPublishResponse504]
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
    body: PostV1NotesNoteIdPublishBody,
) -> Response[
    Union[
        PostV1NotesNoteIdPublishResponse200,
        PostV1NotesNoteIdPublishResponse400,
        PostV1NotesNoteIdPublishResponse401,
        PostV1NotesNoteIdPublishResponse403,
        PostV1NotesNoteIdPublishResponse404,
        PostV1NotesNoteIdPublishResponse422,
        PostV1NotesNoteIdPublishResponse429,
        PostV1NotesNoteIdPublishResponse500,
        PostV1NotesNoteIdPublishResponse502,
        PostV1NotesNoteIdPublishResponse503,
        PostV1NotesNoteIdPublishResponse504,
    ]
]:
    """Publish note

     Publish a note to QR.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PostV1NotesNoteIdPublishBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1NotesNoteIdPublishResponse200, PostV1NotesNoteIdPublishResponse400, PostV1NotesNoteIdPublishResponse401, PostV1NotesNoteIdPublishResponse403, PostV1NotesNoteIdPublishResponse404, PostV1NotesNoteIdPublishResponse422, PostV1NotesNoteIdPublishResponse429, PostV1NotesNoteIdPublishResponse500, PostV1NotesNoteIdPublishResponse502, PostV1NotesNoteIdPublishResponse503, PostV1NotesNoteIdPublishResponse504]]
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
    body: PostV1NotesNoteIdPublishBody,
) -> Optional[
    Union[
        PostV1NotesNoteIdPublishResponse200,
        PostV1NotesNoteIdPublishResponse400,
        PostV1NotesNoteIdPublishResponse401,
        PostV1NotesNoteIdPublishResponse403,
        PostV1NotesNoteIdPublishResponse404,
        PostV1NotesNoteIdPublishResponse422,
        PostV1NotesNoteIdPublishResponse429,
        PostV1NotesNoteIdPublishResponse500,
        PostV1NotesNoteIdPublishResponse502,
        PostV1NotesNoteIdPublishResponse503,
        PostV1NotesNoteIdPublishResponse504,
    ]
]:
    """Publish note

     Publish a note to QR.

    Args:
        note_id (str): The unique identifier of the note to be retrieved or manipulated. Example:
            asda12312312.
        body (PostV1NotesNoteIdPublishBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1NotesNoteIdPublishResponse200, PostV1NotesNoteIdPublishResponse400, PostV1NotesNoteIdPublishResponse401, PostV1NotesNoteIdPublishResponse403, PostV1NotesNoteIdPublishResponse404, PostV1NotesNoteIdPublishResponse422, PostV1NotesNoteIdPublishResponse429, PostV1NotesNoteIdPublishResponse500, PostV1NotesNoteIdPublishResponse502, PostV1NotesNoteIdPublishResponse503, PostV1NotesNoteIdPublishResponse504]
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            body=body,
        )
    ).parsed
