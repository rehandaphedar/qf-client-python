from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_v1_comments_comment_id_response_200 import (
    DeleteV1CommentsCommentIdResponse200,
)
from ...models.delete_v1_comments_comment_id_response_400 import (
    DeleteV1CommentsCommentIdResponse400,
)
from ...models.delete_v1_comments_comment_id_response_401 import (
    DeleteV1CommentsCommentIdResponse401,
)
from ...models.delete_v1_comments_comment_id_response_403 import (
    DeleteV1CommentsCommentIdResponse403,
)
from ...models.delete_v1_comments_comment_id_response_404 import (
    DeleteV1CommentsCommentIdResponse404,
)
from ...models.delete_v1_comments_comment_id_response_422 import (
    DeleteV1CommentsCommentIdResponse422,
)
from ...models.delete_v1_comments_comment_id_response_429 import (
    DeleteV1CommentsCommentIdResponse429,
)
from ...models.delete_v1_comments_comment_id_response_500 import (
    DeleteV1CommentsCommentIdResponse500,
)
from ...models.delete_v1_comments_comment_id_response_502 import (
    DeleteV1CommentsCommentIdResponse502,
)
from ...models.delete_v1_comments_comment_id_response_503 import (
    DeleteV1CommentsCommentIdResponse503,
)
from ...models.delete_v1_comments_comment_id_response_504 import (
    DeleteV1CommentsCommentIdResponse504,
)
from ...types import Response


def _get_kwargs(
    comment_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/comments/{comment_id}".format(
            comment_id=comment_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        DeleteV1CommentsCommentIdResponse200,
        DeleteV1CommentsCommentIdResponse400,
        DeleteV1CommentsCommentIdResponse401,
        DeleteV1CommentsCommentIdResponse403,
        DeleteV1CommentsCommentIdResponse404,
        DeleteV1CommentsCommentIdResponse422,
        DeleteV1CommentsCommentIdResponse429,
        DeleteV1CommentsCommentIdResponse500,
        DeleteV1CommentsCommentIdResponse502,
        DeleteV1CommentsCommentIdResponse503,
        DeleteV1CommentsCommentIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = DeleteV1CommentsCommentIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteV1CommentsCommentIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteV1CommentsCommentIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteV1CommentsCommentIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteV1CommentsCommentIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = DeleteV1CommentsCommentIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = DeleteV1CommentsCommentIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteV1CommentsCommentIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = DeleteV1CommentsCommentIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = DeleteV1CommentsCommentIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = DeleteV1CommentsCommentIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        DeleteV1CommentsCommentIdResponse200,
        DeleteV1CommentsCommentIdResponse400,
        DeleteV1CommentsCommentIdResponse401,
        DeleteV1CommentsCommentIdResponse403,
        DeleteV1CommentsCommentIdResponse404,
        DeleteV1CommentsCommentIdResponse422,
        DeleteV1CommentsCommentIdResponse429,
        DeleteV1CommentsCommentIdResponse500,
        DeleteV1CommentsCommentIdResponse502,
        DeleteV1CommentsCommentIdResponse503,
        DeleteV1CommentsCommentIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    comment_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1CommentsCommentIdResponse200,
        DeleteV1CommentsCommentIdResponse400,
        DeleteV1CommentsCommentIdResponse401,
        DeleteV1CommentsCommentIdResponse403,
        DeleteV1CommentsCommentIdResponse404,
        DeleteV1CommentsCommentIdResponse422,
        DeleteV1CommentsCommentIdResponse429,
        DeleteV1CommentsCommentIdResponse500,
        DeleteV1CommentsCommentIdResponse502,
        DeleteV1CommentsCommentIdResponse503,
        DeleteV1CommentsCommentIdResponse504,
    ]
]:
    """Delete a comment

     Delete a comment.

    Args:
        comment_id (str): The id of the comment to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1CommentsCommentIdResponse200, DeleteV1CommentsCommentIdResponse400, DeleteV1CommentsCommentIdResponse401, DeleteV1CommentsCommentIdResponse403, DeleteV1CommentsCommentIdResponse404, DeleteV1CommentsCommentIdResponse422, DeleteV1CommentsCommentIdResponse429, DeleteV1CommentsCommentIdResponse500, DeleteV1CommentsCommentIdResponse502, DeleteV1CommentsCommentIdResponse503, DeleteV1CommentsCommentIdResponse504]]
    """

    kwargs = _get_kwargs(
        comment_id=comment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    comment_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1CommentsCommentIdResponse200,
        DeleteV1CommentsCommentIdResponse400,
        DeleteV1CommentsCommentIdResponse401,
        DeleteV1CommentsCommentIdResponse403,
        DeleteV1CommentsCommentIdResponse404,
        DeleteV1CommentsCommentIdResponse422,
        DeleteV1CommentsCommentIdResponse429,
        DeleteV1CommentsCommentIdResponse500,
        DeleteV1CommentsCommentIdResponse502,
        DeleteV1CommentsCommentIdResponse503,
        DeleteV1CommentsCommentIdResponse504,
    ]
]:
    """Delete a comment

     Delete a comment.

    Args:
        comment_id (str): The id of the comment to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1CommentsCommentIdResponse200, DeleteV1CommentsCommentIdResponse400, DeleteV1CommentsCommentIdResponse401, DeleteV1CommentsCommentIdResponse403, DeleteV1CommentsCommentIdResponse404, DeleteV1CommentsCommentIdResponse422, DeleteV1CommentsCommentIdResponse429, DeleteV1CommentsCommentIdResponse500, DeleteV1CommentsCommentIdResponse502, DeleteV1CommentsCommentIdResponse503, DeleteV1CommentsCommentIdResponse504]
    """

    return sync_detailed(
        comment_id=comment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    comment_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        DeleteV1CommentsCommentIdResponse200,
        DeleteV1CommentsCommentIdResponse400,
        DeleteV1CommentsCommentIdResponse401,
        DeleteV1CommentsCommentIdResponse403,
        DeleteV1CommentsCommentIdResponse404,
        DeleteV1CommentsCommentIdResponse422,
        DeleteV1CommentsCommentIdResponse429,
        DeleteV1CommentsCommentIdResponse500,
        DeleteV1CommentsCommentIdResponse502,
        DeleteV1CommentsCommentIdResponse503,
        DeleteV1CommentsCommentIdResponse504,
    ]
]:
    """Delete a comment

     Delete a comment.

    Args:
        comment_id (str): The id of the comment to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1CommentsCommentIdResponse200, DeleteV1CommentsCommentIdResponse400, DeleteV1CommentsCommentIdResponse401, DeleteV1CommentsCommentIdResponse403, DeleteV1CommentsCommentIdResponse404, DeleteV1CommentsCommentIdResponse422, DeleteV1CommentsCommentIdResponse429, DeleteV1CommentsCommentIdResponse500, DeleteV1CommentsCommentIdResponse502, DeleteV1CommentsCommentIdResponse503, DeleteV1CommentsCommentIdResponse504]]
    """

    kwargs = _get_kwargs(
        comment_id=comment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    comment_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        DeleteV1CommentsCommentIdResponse200,
        DeleteV1CommentsCommentIdResponse400,
        DeleteV1CommentsCommentIdResponse401,
        DeleteV1CommentsCommentIdResponse403,
        DeleteV1CommentsCommentIdResponse404,
        DeleteV1CommentsCommentIdResponse422,
        DeleteV1CommentsCommentIdResponse429,
        DeleteV1CommentsCommentIdResponse500,
        DeleteV1CommentsCommentIdResponse502,
        DeleteV1CommentsCommentIdResponse503,
        DeleteV1CommentsCommentIdResponse504,
    ]
]:
    """Delete a comment

     Delete a comment.

    Args:
        comment_id (str): The id of the comment to be deleted. Example: 1234.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1CommentsCommentIdResponse200, DeleteV1CommentsCommentIdResponse400, DeleteV1CommentsCommentIdResponse401, DeleteV1CommentsCommentIdResponse403, DeleteV1CommentsCommentIdResponse404, DeleteV1CommentsCommentIdResponse422, DeleteV1CommentsCommentIdResponse429, DeleteV1CommentsCommentIdResponse500, DeleteV1CommentsCommentIdResponse502, DeleteV1CommentsCommentIdResponse503, DeleteV1CommentsCommentIdResponse504]
    """

    return (
        await asyncio_detailed(
            comment_id=comment_id,
            client=client,
        )
    ).parsed
