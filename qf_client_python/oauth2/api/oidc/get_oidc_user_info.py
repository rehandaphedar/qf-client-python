from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_oidc_user_info_response_200 import GetOidcUserInfoResponse200
from ...models.get_oidc_user_info_response_401 import GetOidcUserInfoResponse401
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/userinfo",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]:
    if response.status_code == 200:
        response_200 = GetOidcUserInfoResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = GetOidcUserInfoResponse401.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]:
    """OpenID Connect Userinfo

     This endpoint returns the payload of the ID Token, including `session.id_token` values, of
    the provided OAuth 2.0 Access Token's consent request.

    In the case of authentication error, a WWW-Authenticate header might be set in the response
    with more information about the error. See [the
    spec](https://datatracker.ietf.org/doc/html/rfc6750#section-3)
    for more details about header format.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Optional[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]:
    """OpenID Connect Userinfo

     This endpoint returns the payload of the ID Token, including `session.id_token` values, of
    the provided OAuth 2.0 Access Token's consent request.

    In the case of authentication error, a WWW-Authenticate header might be set in the response
    with more information about the error. See [the
    spec](https://datatracker.ietf.org/doc/html/rfc6750#section-3)
    for more details about header format.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]:
    """OpenID Connect Userinfo

     This endpoint returns the payload of the ID Token, including `session.id_token` values, of
    the provided OAuth 2.0 Access Token's consent request.

    In the case of authentication error, a WWW-Authenticate header might be set in the response
    with more information about the error. See [the
    spec](https://datatracker.ietf.org/doc/html/rfc6750#section-3)
    for more details about header format.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Optional[Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]]:
    """OpenID Connect Userinfo

     This endpoint returns the payload of the ID Token, including `session.id_token` values, of
    the provided OAuth 2.0 Access Token's consent request.

    In the case of authentication error, a WWW-Authenticate header might be set in the response
    with more information about the error. See [the
    spec](https://datatracker.ietf.org/doc/html/rfc6750#section-3)
    for more details about header format.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetOidcUserInfoResponse200, GetOidcUserInfoResponse401]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
