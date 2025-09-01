from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.introspect_oauth_2_token_body import IntrospectOauth2TokenBody
from ...models.introspect_oauth_2_token_response_200 import (
    IntrospectOauth2TokenResponse200,
)
from ...models.introspect_oauth_2_token_response_400 import (
    IntrospectOauth2TokenResponse400,
)
from ...models.introspect_oauth_2_token_response_401 import (
    IntrospectOauth2TokenResponse401,
)
from ...types import Response


def _get_kwargs(
    *,
    body: IntrospectOauth2TokenBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/oauth2/introspect",
    }

    _kwargs["data"] = body.to_dict()

    headers["Content-Type"] = "application/x-www-form-urlencoded"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        IntrospectOauth2TokenResponse200,
        IntrospectOauth2TokenResponse400,
        IntrospectOauth2TokenResponse401,
    ]
]:
    if response.status_code == 200:
        response_200 = IntrospectOauth2TokenResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = IntrospectOauth2TokenResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = IntrospectOauth2TokenResponse401.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        IntrospectOauth2TokenResponse200,
        IntrospectOauth2TokenResponse400,
        IntrospectOauth2TokenResponse401,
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
    client: AuthenticatedClient,
    body: IntrospectOauth2TokenBody,
) -> Response[
    Union[
        IntrospectOauth2TokenResponse200,
        IntrospectOauth2TokenResponse400,
        IntrospectOauth2TokenResponse401,
    ]
]:
    """Introspect OAuth2 Access and Refresh Tokens

     The introspection endpoint allows to check if a token (both refresh and access) is active or not. An
    active token
    is neither expired nor revoked. If a token is active, additional information on the token will be
    included. You can
    set additional data for a token by setting `session.access_token` during the consent flow.

    Args:
        body (IntrospectOauth2TokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[IntrospectOauth2TokenResponse200, IntrospectOauth2TokenResponse400, IntrospectOauth2TokenResponse401]]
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
    client: AuthenticatedClient,
    body: IntrospectOauth2TokenBody,
) -> Optional[
    Union[
        IntrospectOauth2TokenResponse200,
        IntrospectOauth2TokenResponse400,
        IntrospectOauth2TokenResponse401,
    ]
]:
    """Introspect OAuth2 Access and Refresh Tokens

     The introspection endpoint allows to check if a token (both refresh and access) is active or not. An
    active token
    is neither expired nor revoked. If a token is active, additional information on the token will be
    included. You can
    set additional data for a token by setting `session.access_token` during the consent flow.

    Args:
        body (IntrospectOauth2TokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[IntrospectOauth2TokenResponse200, IntrospectOauth2TokenResponse400, IntrospectOauth2TokenResponse401]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: IntrospectOauth2TokenBody,
) -> Response[
    Union[
        IntrospectOauth2TokenResponse200,
        IntrospectOauth2TokenResponse400,
        IntrospectOauth2TokenResponse401,
    ]
]:
    """Introspect OAuth2 Access and Refresh Tokens

     The introspection endpoint allows to check if a token (both refresh and access) is active or not. An
    active token
    is neither expired nor revoked. If a token is active, additional information on the token will be
    included. You can
    set additional data for a token by setting `session.access_token` during the consent flow.

    Args:
        body (IntrospectOauth2TokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[IntrospectOauth2TokenResponse200, IntrospectOauth2TokenResponse400, IntrospectOauth2TokenResponse401]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: IntrospectOauth2TokenBody,
) -> Optional[
    Union[
        IntrospectOauth2TokenResponse200,
        IntrospectOauth2TokenResponse400,
        IntrospectOauth2TokenResponse401,
    ]
]:
    """Introspect OAuth2 Access and Refresh Tokens

     The introspection endpoint allows to check if a token (both refresh and access) is active or not. An
    active token
    is neither expired nor revoked. If a token is active, additional information on the token will be
    included. You can
    set additional data for a token by setting `session.access_token` during the consent flow.

    Args:
        body (IntrospectOauth2TokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[IntrospectOauth2TokenResponse200, IntrospectOauth2TokenResponse400, IntrospectOauth2TokenResponse401]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
