from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.oauth_2_authorize_response_400 import Oauth2AuthorizeResponse400
from ...models.oauth_2_authorize_response_type import Oauth2AuthorizeResponseType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    response_type: Oauth2AuthorizeResponseType,
    client_id: str,
    redirect_uri: str,
    scope: str,
    state: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_response_type = response_type.value
    params["response_type"] = json_response_type

    params["client_id"] = client_id

    params["redirect_uri"] = redirect_uri

    params["scope"] = scope

    params["state"] = state

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/oauth2/auth",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Any, Oauth2AuthorizeResponse400]]:
    if response.status_code == 302:
        response_302 = cast(Any, None)
        return response_302

    if response.status_code == 400:
        response_400 = Oauth2AuthorizeResponse400.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, Oauth2AuthorizeResponse400]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    response_type: Oauth2AuthorizeResponseType,
    client_id: str,
    redirect_uri: str,
    scope: str,
    state: Union[Unset, str] = UNSET,
) -> Response[Union[Any, Oauth2AuthorizeResponse400]]:
    """OAuth 2.0 Authorize Endpoint

     This endpoint is used to start the authorization process. The client redirects the user to this
    endpoint to request authorization. The user will be prompted to log in and grant permission to the
    client application.

    Use open source libraries to perform OAuth 2.0 and OpenID Connect available for any programming
    language. You can find a list of libraries at https://oauth.net/code/

    For now, you can only use grant_type `authorization_code` and `refresh_token` in the /oauth2/token
    endpoint

    Args:
        response_type (Oauth2AuthorizeResponseType):  Example: code.
        client_id (str):  Example: quran-demo.
        redirect_uri (str):  Example: https://oauth2-client-example.quran.foundation/callback.
        scope (str):  Example: bookmark.read reading_session preference.
        state (Union[Unset, str]):  Example: veimvfgqexjicockrwsgcb333o3a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Oauth2AuthorizeResponse400]]
    """

    kwargs = _get_kwargs(
        response_type=response_type,
        client_id=client_id,
        redirect_uri=redirect_uri,
        scope=scope,
        state=state,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    response_type: Oauth2AuthorizeResponseType,
    client_id: str,
    redirect_uri: str,
    scope: str,
    state: Union[Unset, str] = UNSET,
) -> Optional[Union[Any, Oauth2AuthorizeResponse400]]:
    """OAuth 2.0 Authorize Endpoint

     This endpoint is used to start the authorization process. The client redirects the user to this
    endpoint to request authorization. The user will be prompted to log in and grant permission to the
    client application.

    Use open source libraries to perform OAuth 2.0 and OpenID Connect available for any programming
    language. You can find a list of libraries at https://oauth.net/code/

    For now, you can only use grant_type `authorization_code` and `refresh_token` in the /oauth2/token
    endpoint

    Args:
        response_type (Oauth2AuthorizeResponseType):  Example: code.
        client_id (str):  Example: quran-demo.
        redirect_uri (str):  Example: https://oauth2-client-example.quran.foundation/callback.
        scope (str):  Example: bookmark.read reading_session preference.
        state (Union[Unset, str]):  Example: veimvfgqexjicockrwsgcb333o3a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Oauth2AuthorizeResponse400]
    """

    return sync_detailed(
        client=client,
        response_type=response_type,
        client_id=client_id,
        redirect_uri=redirect_uri,
        scope=scope,
        state=state,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    response_type: Oauth2AuthorizeResponseType,
    client_id: str,
    redirect_uri: str,
    scope: str,
    state: Union[Unset, str] = UNSET,
) -> Response[Union[Any, Oauth2AuthorizeResponse400]]:
    """OAuth 2.0 Authorize Endpoint

     This endpoint is used to start the authorization process. The client redirects the user to this
    endpoint to request authorization. The user will be prompted to log in and grant permission to the
    client application.

    Use open source libraries to perform OAuth 2.0 and OpenID Connect available for any programming
    language. You can find a list of libraries at https://oauth.net/code/

    For now, you can only use grant_type `authorization_code` and `refresh_token` in the /oauth2/token
    endpoint

    Args:
        response_type (Oauth2AuthorizeResponseType):  Example: code.
        client_id (str):  Example: quran-demo.
        redirect_uri (str):  Example: https://oauth2-client-example.quran.foundation/callback.
        scope (str):  Example: bookmark.read reading_session preference.
        state (Union[Unset, str]):  Example: veimvfgqexjicockrwsgcb333o3a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Oauth2AuthorizeResponse400]]
    """

    kwargs = _get_kwargs(
        response_type=response_type,
        client_id=client_id,
        redirect_uri=redirect_uri,
        scope=scope,
        state=state,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    response_type: Oauth2AuthorizeResponseType,
    client_id: str,
    redirect_uri: str,
    scope: str,
    state: Union[Unset, str] = UNSET,
) -> Optional[Union[Any, Oauth2AuthorizeResponse400]]:
    """OAuth 2.0 Authorize Endpoint

     This endpoint is used to start the authorization process. The client redirects the user to this
    endpoint to request authorization. The user will be prompted to log in and grant permission to the
    client application.

    Use open source libraries to perform OAuth 2.0 and OpenID Connect available for any programming
    language. You can find a list of libraries at https://oauth.net/code/

    For now, you can only use grant_type `authorization_code` and `refresh_token` in the /oauth2/token
    endpoint

    Args:
        response_type (Oauth2AuthorizeResponseType):  Example: code.
        client_id (str):  Example: quran-demo.
        redirect_uri (str):  Example: https://oauth2-client-example.quran.foundation/callback.
        scope (str):  Example: bookmark.read reading_session preference.
        state (Union[Unset, str]):  Example: veimvfgqexjicockrwsgcb333o3a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Oauth2AuthorizeResponse400]
    """

    return (
        await asyncio_detailed(
            client=client,
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
        )
    ).parsed
