from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.oauth_2_token_exchange_body import Oauth2TokenExchangeBody
from ...models.oauth_2_token_exchange_response_200 import Oauth2TokenExchangeResponse200
from ...models.oauth_2_token_exchange_response_400 import Oauth2TokenExchangeResponse400
from ...models.oauth_2_token_exchange_response_401 import Oauth2TokenExchangeResponse401
from ...types import Response


def _get_kwargs(
    *,
    body: Oauth2TokenExchangeBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/oauth2/token",
    }

    _kwargs["data"] = body.to_dict()

    headers["Content-Type"] = "application/x-www-form-urlencoded"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        Oauth2TokenExchangeResponse200,
        Oauth2TokenExchangeResponse400,
        Oauth2TokenExchangeResponse401,
    ]
]:
    if response.status_code == 200:
        response_200 = Oauth2TokenExchangeResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Oauth2TokenExchangeResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Oauth2TokenExchangeResponse401.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        Oauth2TokenExchangeResponse200,
        Oauth2TokenExchangeResponse400,
        Oauth2TokenExchangeResponse401,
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
    body: Oauth2TokenExchangeBody,
) -> Response[
    Union[
        Oauth2TokenExchangeResponse200,
        Oauth2TokenExchangeResponse400,
        Oauth2TokenExchangeResponse401,
    ]
]:
    """The OAuth 2.0 Token Endpoint

     This endpoint is used by your application to obtain an access token or a refresh token. It is used
    by all flows except for the Implicit Flow because in that case an access token is issued directly.

    1. In the Client Credentials Flow, the application authenticates using a set of credentials and then
    gets an access token.
    2. In the Authorization Code Flow, the application exchanges an authorization code for an access
    token.
    3. In the Refresh Token Flow, the application uses a refresh token to obtain a new access token.

    Args:
        body (Oauth2TokenExchangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Oauth2TokenExchangeResponse200, Oauth2TokenExchangeResponse400, Oauth2TokenExchangeResponse401]]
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
    body: Oauth2TokenExchangeBody,
) -> Optional[
    Union[
        Oauth2TokenExchangeResponse200,
        Oauth2TokenExchangeResponse400,
        Oauth2TokenExchangeResponse401,
    ]
]:
    """The OAuth 2.0 Token Endpoint

     This endpoint is used by your application to obtain an access token or a refresh token. It is used
    by all flows except for the Implicit Flow because in that case an access token is issued directly.

    1. In the Client Credentials Flow, the application authenticates using a set of credentials and then
    gets an access token.
    2. In the Authorization Code Flow, the application exchanges an authorization code for an access
    token.
    3. In the Refresh Token Flow, the application uses a refresh token to obtain a new access token.

    Args:
        body (Oauth2TokenExchangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Oauth2TokenExchangeResponse200, Oauth2TokenExchangeResponse400, Oauth2TokenExchangeResponse401]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: Oauth2TokenExchangeBody,
) -> Response[
    Union[
        Oauth2TokenExchangeResponse200,
        Oauth2TokenExchangeResponse400,
        Oauth2TokenExchangeResponse401,
    ]
]:
    """The OAuth 2.0 Token Endpoint

     This endpoint is used by your application to obtain an access token or a refresh token. It is used
    by all flows except for the Implicit Flow because in that case an access token is issued directly.

    1. In the Client Credentials Flow, the application authenticates using a set of credentials and then
    gets an access token.
    2. In the Authorization Code Flow, the application exchanges an authorization code for an access
    token.
    3. In the Refresh Token Flow, the application uses a refresh token to obtain a new access token.

    Args:
        body (Oauth2TokenExchangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Oauth2TokenExchangeResponse200, Oauth2TokenExchangeResponse400, Oauth2TokenExchangeResponse401]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: Oauth2TokenExchangeBody,
) -> Optional[
    Union[
        Oauth2TokenExchangeResponse200,
        Oauth2TokenExchangeResponse400,
        Oauth2TokenExchangeResponse401,
    ]
]:
    """The OAuth 2.0 Token Endpoint

     This endpoint is used by your application to obtain an access token or a refresh token. It is used
    by all flows except for the Implicit Flow because in that case an access token is issued directly.

    1. In the Client Credentials Flow, the application authenticates using a set of credentials and then
    gets an access token.
    2. In the Authorization Code Flow, the application exchanges an authorization code for an access
    token.
    3. In the Refresh Token Flow, the application uses a refresh token to obtain a new access token.

    Args:
        body (Oauth2TokenExchangeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Oauth2TokenExchangeResponse200, Oauth2TokenExchangeResponse400, Oauth2TokenExchangeResponse401]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
