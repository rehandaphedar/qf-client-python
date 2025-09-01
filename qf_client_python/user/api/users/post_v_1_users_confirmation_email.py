from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_users_confirmation_email_body import (
    PostV1UsersConfirmationEmailBody,
)
from ...models.post_v1_users_confirmation_email_response_200 import (
    PostV1UsersConfirmationEmailResponse200,
)
from ...models.post_v1_users_confirmation_email_response_400 import (
    PostV1UsersConfirmationEmailResponse400,
)
from ...models.post_v1_users_confirmation_email_response_401 import (
    PostV1UsersConfirmationEmailResponse401,
)
from ...models.post_v1_users_confirmation_email_response_403 import (
    PostV1UsersConfirmationEmailResponse403,
)
from ...models.post_v1_users_confirmation_email_response_404 import (
    PostV1UsersConfirmationEmailResponse404,
)
from ...models.post_v1_users_confirmation_email_response_422 import (
    PostV1UsersConfirmationEmailResponse422,
)
from ...models.post_v1_users_confirmation_email_response_429 import (
    PostV1UsersConfirmationEmailResponse429,
)
from ...models.post_v1_users_confirmation_email_response_500 import (
    PostV1UsersConfirmationEmailResponse500,
)
from ...models.post_v1_users_confirmation_email_response_502 import (
    PostV1UsersConfirmationEmailResponse502,
)
from ...models.post_v1_users_confirmation_email_response_503 import (
    PostV1UsersConfirmationEmailResponse503,
)
from ...models.post_v1_users_confirmation_email_response_504 import (
    PostV1UsersConfirmationEmailResponse504,
)
from ...types import Response


def _get_kwargs(
    *,
    body: PostV1UsersConfirmationEmailBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/users/confirmationEmail",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1UsersConfirmationEmailResponse200,
        PostV1UsersConfirmationEmailResponse400,
        PostV1UsersConfirmationEmailResponse401,
        PostV1UsersConfirmationEmailResponse403,
        PostV1UsersConfirmationEmailResponse404,
        PostV1UsersConfirmationEmailResponse422,
        PostV1UsersConfirmationEmailResponse429,
        PostV1UsersConfirmationEmailResponse500,
        PostV1UsersConfirmationEmailResponse502,
        PostV1UsersConfirmationEmailResponse503,
        PostV1UsersConfirmationEmailResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1UsersConfirmationEmailResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = PostV1UsersConfirmationEmailResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = PostV1UsersConfirmationEmailResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = PostV1UsersConfirmationEmailResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = PostV1UsersConfirmationEmailResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = PostV1UsersConfirmationEmailResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = PostV1UsersConfirmationEmailResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = PostV1UsersConfirmationEmailResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = PostV1UsersConfirmationEmailResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = PostV1UsersConfirmationEmailResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = PostV1UsersConfirmationEmailResponse504.from_dict(
            response.json()
        )

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1UsersConfirmationEmailResponse200,
        PostV1UsersConfirmationEmailResponse400,
        PostV1UsersConfirmationEmailResponse401,
        PostV1UsersConfirmationEmailResponse403,
        PostV1UsersConfirmationEmailResponse404,
        PostV1UsersConfirmationEmailResponse422,
        PostV1UsersConfirmationEmailResponse429,
        PostV1UsersConfirmationEmailResponse500,
        PostV1UsersConfirmationEmailResponse502,
        PostV1UsersConfirmationEmailResponse503,
        PostV1UsersConfirmationEmailResponse504,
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
    body: PostV1UsersConfirmationEmailBody,
) -> Response[
    Union[
        PostV1UsersConfirmationEmailResponse200,
        PostV1UsersConfirmationEmailResponse400,
        PostV1UsersConfirmationEmailResponse401,
        PostV1UsersConfirmationEmailResponse403,
        PostV1UsersConfirmationEmailResponse404,
        PostV1UsersConfirmationEmailResponse422,
        PostV1UsersConfirmationEmailResponse429,
        PostV1UsersConfirmationEmailResponse500,
        PostV1UsersConfirmationEmailResponse502,
        PostV1UsersConfirmationEmailResponse503,
        PostV1UsersConfirmationEmailResponse504,
    ]
]:
    """Send account confirmation email

     Send account confirmation email.

    Args:
        body (PostV1UsersConfirmationEmailBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1UsersConfirmationEmailResponse200, PostV1UsersConfirmationEmailResponse400, PostV1UsersConfirmationEmailResponse401, PostV1UsersConfirmationEmailResponse403, PostV1UsersConfirmationEmailResponse404, PostV1UsersConfirmationEmailResponse422, PostV1UsersConfirmationEmailResponse429, PostV1UsersConfirmationEmailResponse500, PostV1UsersConfirmationEmailResponse502, PostV1UsersConfirmationEmailResponse503, PostV1UsersConfirmationEmailResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersConfirmationEmailBody,
) -> Optional[
    Union[
        PostV1UsersConfirmationEmailResponse200,
        PostV1UsersConfirmationEmailResponse400,
        PostV1UsersConfirmationEmailResponse401,
        PostV1UsersConfirmationEmailResponse403,
        PostV1UsersConfirmationEmailResponse404,
        PostV1UsersConfirmationEmailResponse422,
        PostV1UsersConfirmationEmailResponse429,
        PostV1UsersConfirmationEmailResponse500,
        PostV1UsersConfirmationEmailResponse502,
        PostV1UsersConfirmationEmailResponse503,
        PostV1UsersConfirmationEmailResponse504,
    ]
]:
    """Send account confirmation email

     Send account confirmation email.

    Args:
        body (PostV1UsersConfirmationEmailBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1UsersConfirmationEmailResponse200, PostV1UsersConfirmationEmailResponse400, PostV1UsersConfirmationEmailResponse401, PostV1UsersConfirmationEmailResponse403, PostV1UsersConfirmationEmailResponse404, PostV1UsersConfirmationEmailResponse422, PostV1UsersConfirmationEmailResponse429, PostV1UsersConfirmationEmailResponse500, PostV1UsersConfirmationEmailResponse502, PostV1UsersConfirmationEmailResponse503, PostV1UsersConfirmationEmailResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersConfirmationEmailBody,
) -> Response[
    Union[
        PostV1UsersConfirmationEmailResponse200,
        PostV1UsersConfirmationEmailResponse400,
        PostV1UsersConfirmationEmailResponse401,
        PostV1UsersConfirmationEmailResponse403,
        PostV1UsersConfirmationEmailResponse404,
        PostV1UsersConfirmationEmailResponse422,
        PostV1UsersConfirmationEmailResponse429,
        PostV1UsersConfirmationEmailResponse500,
        PostV1UsersConfirmationEmailResponse502,
        PostV1UsersConfirmationEmailResponse503,
        PostV1UsersConfirmationEmailResponse504,
    ]
]:
    """Send account confirmation email

     Send account confirmation email.

    Args:
        body (PostV1UsersConfirmationEmailBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1UsersConfirmationEmailResponse200, PostV1UsersConfirmationEmailResponse400, PostV1UsersConfirmationEmailResponse401, PostV1UsersConfirmationEmailResponse403, PostV1UsersConfirmationEmailResponse404, PostV1UsersConfirmationEmailResponse422, PostV1UsersConfirmationEmailResponse429, PostV1UsersConfirmationEmailResponse500, PostV1UsersConfirmationEmailResponse502, PostV1UsersConfirmationEmailResponse503, PostV1UsersConfirmationEmailResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersConfirmationEmailBody,
) -> Optional[
    Union[
        PostV1UsersConfirmationEmailResponse200,
        PostV1UsersConfirmationEmailResponse400,
        PostV1UsersConfirmationEmailResponse401,
        PostV1UsersConfirmationEmailResponse403,
        PostV1UsersConfirmationEmailResponse404,
        PostV1UsersConfirmationEmailResponse422,
        PostV1UsersConfirmationEmailResponse429,
        PostV1UsersConfirmationEmailResponse500,
        PostV1UsersConfirmationEmailResponse502,
        PostV1UsersConfirmationEmailResponse503,
        PostV1UsersConfirmationEmailResponse504,
    ]
]:
    """Send account confirmation email

     Send account confirmation email.

    Args:
        body (PostV1UsersConfirmationEmailBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1UsersConfirmationEmailResponse200, PostV1UsersConfirmationEmailResponse400, PostV1UsersConfirmationEmailResponse401, PostV1UsersConfirmationEmailResponse403, PostV1UsersConfirmationEmailResponse404, PostV1UsersConfirmationEmailResponse422, PostV1UsersConfirmationEmailResponse429, PostV1UsersConfirmationEmailResponse500, PostV1UsersConfirmationEmailResponse502, PostV1UsersConfirmationEmailResponse503, PostV1UsersConfirmationEmailResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
