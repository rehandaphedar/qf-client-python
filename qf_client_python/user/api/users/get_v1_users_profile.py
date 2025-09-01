from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_users_profile_response_200 import GetV1UsersProfileResponse200
from ...models.get_v1_users_profile_response_400 import GetV1UsersProfileResponse400
from ...models.get_v1_users_profile_response_401 import GetV1UsersProfileResponse401
from ...models.get_v1_users_profile_response_403 import GetV1UsersProfileResponse403
from ...models.get_v1_users_profile_response_404 import GetV1UsersProfileResponse404
from ...models.get_v1_users_profile_response_422 import GetV1UsersProfileResponse422
from ...models.get_v1_users_profile_response_429 import GetV1UsersProfileResponse429
from ...models.get_v1_users_profile_response_500 import GetV1UsersProfileResponse500
from ...models.get_v1_users_profile_response_502 import GetV1UsersProfileResponse502
from ...models.get_v1_users_profile_response_503 import GetV1UsersProfileResponse503
from ...models.get_v1_users_profile_response_504 import GetV1UsersProfileResponse504
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/users/profile",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1UsersProfileResponse200,
        GetV1UsersProfileResponse400,
        GetV1UsersProfileResponse401,
        GetV1UsersProfileResponse403,
        GetV1UsersProfileResponse404,
        GetV1UsersProfileResponse422,
        GetV1UsersProfileResponse429,
        GetV1UsersProfileResponse500,
        GetV1UsersProfileResponse502,
        GetV1UsersProfileResponse503,
        GetV1UsersProfileResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1UsersProfileResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1UsersProfileResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1UsersProfileResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1UsersProfileResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1UsersProfileResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1UsersProfileResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1UsersProfileResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1UsersProfileResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1UsersProfileResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1UsersProfileResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1UsersProfileResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1UsersProfileResponse200,
        GetV1UsersProfileResponse400,
        GetV1UsersProfileResponse401,
        GetV1UsersProfileResponse403,
        GetV1UsersProfileResponse404,
        GetV1UsersProfileResponse422,
        GetV1UsersProfileResponse429,
        GetV1UsersProfileResponse500,
        GetV1UsersProfileResponse502,
        GetV1UsersProfileResponse503,
        GetV1UsersProfileResponse504,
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
) -> Response[
    Union[
        GetV1UsersProfileResponse200,
        GetV1UsersProfileResponse400,
        GetV1UsersProfileResponse401,
        GetV1UsersProfileResponse403,
        GetV1UsersProfileResponse404,
        GetV1UsersProfileResponse422,
        GetV1UsersProfileResponse429,
        GetV1UsersProfileResponse500,
        GetV1UsersProfileResponse502,
        GetV1UsersProfileResponse503,
        GetV1UsersProfileResponse504,
    ]
]:
    """Get User Profile

     Get user profile.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1UsersProfileResponse200, GetV1UsersProfileResponse400, GetV1UsersProfileResponse401, GetV1UsersProfileResponse403, GetV1UsersProfileResponse404, GetV1UsersProfileResponse422, GetV1UsersProfileResponse429, GetV1UsersProfileResponse500, GetV1UsersProfileResponse502, GetV1UsersProfileResponse503, GetV1UsersProfileResponse504]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        GetV1UsersProfileResponse200,
        GetV1UsersProfileResponse400,
        GetV1UsersProfileResponse401,
        GetV1UsersProfileResponse403,
        GetV1UsersProfileResponse404,
        GetV1UsersProfileResponse422,
        GetV1UsersProfileResponse429,
        GetV1UsersProfileResponse500,
        GetV1UsersProfileResponse502,
        GetV1UsersProfileResponse503,
        GetV1UsersProfileResponse504,
    ]
]:
    """Get User Profile

     Get user profile.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1UsersProfileResponse200, GetV1UsersProfileResponse400, GetV1UsersProfileResponse401, GetV1UsersProfileResponse403, GetV1UsersProfileResponse404, GetV1UsersProfileResponse422, GetV1UsersProfileResponse429, GetV1UsersProfileResponse500, GetV1UsersProfileResponse502, GetV1UsersProfileResponse503, GetV1UsersProfileResponse504]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        GetV1UsersProfileResponse200,
        GetV1UsersProfileResponse400,
        GetV1UsersProfileResponse401,
        GetV1UsersProfileResponse403,
        GetV1UsersProfileResponse404,
        GetV1UsersProfileResponse422,
        GetV1UsersProfileResponse429,
        GetV1UsersProfileResponse500,
        GetV1UsersProfileResponse502,
        GetV1UsersProfileResponse503,
        GetV1UsersProfileResponse504,
    ]
]:
    """Get User Profile

     Get user profile.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1UsersProfileResponse200, GetV1UsersProfileResponse400, GetV1UsersProfileResponse401, GetV1UsersProfileResponse403, GetV1UsersProfileResponse404, GetV1UsersProfileResponse422, GetV1UsersProfileResponse429, GetV1UsersProfileResponse500, GetV1UsersProfileResponse502, GetV1UsersProfileResponse503, GetV1UsersProfileResponse504]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        GetV1UsersProfileResponse200,
        GetV1UsersProfileResponse400,
        GetV1UsersProfileResponse401,
        GetV1UsersProfileResponse403,
        GetV1UsersProfileResponse404,
        GetV1UsersProfileResponse422,
        GetV1UsersProfileResponse429,
        GetV1UsersProfileResponse500,
        GetV1UsersProfileResponse502,
        GetV1UsersProfileResponse503,
        GetV1UsersProfileResponse504,
    ]
]:
    """Get User Profile

     Get user profile.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1UsersProfileResponse200, GetV1UsersProfileResponse400, GetV1UsersProfileResponse401, GetV1UsersProfileResponse403, GetV1UsersProfileResponse404, GetV1UsersProfileResponse422, GetV1UsersProfileResponse429, GetV1UsersProfileResponse500, GetV1UsersProfileResponse502, GetV1UsersProfileResponse503, GetV1UsersProfileResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
