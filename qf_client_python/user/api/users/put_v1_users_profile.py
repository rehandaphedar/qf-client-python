from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.put_v1_users_profile_body import PutV1UsersProfileBody
from ...models.put_v1_users_profile_response_200 import PutV1UsersProfileResponse200
from ...models.put_v1_users_profile_response_400 import PutV1UsersProfileResponse400
from ...models.put_v1_users_profile_response_401 import PutV1UsersProfileResponse401
from ...models.put_v1_users_profile_response_403 import PutV1UsersProfileResponse403
from ...models.put_v1_users_profile_response_404 import PutV1UsersProfileResponse404
from ...models.put_v1_users_profile_response_422 import PutV1UsersProfileResponse422
from ...models.put_v1_users_profile_response_429 import PutV1UsersProfileResponse429
from ...models.put_v1_users_profile_response_500 import PutV1UsersProfileResponse500
from ...models.put_v1_users_profile_response_502 import PutV1UsersProfileResponse502
from ...models.put_v1_users_profile_response_503 import PutV1UsersProfileResponse503
from ...models.put_v1_users_profile_response_504 import PutV1UsersProfileResponse504
from ...types import Response


def _get_kwargs(
    *,
    body: PutV1UsersProfileBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/users/profile",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PutV1UsersProfileResponse200,
        PutV1UsersProfileResponse400,
        PutV1UsersProfileResponse401,
        PutV1UsersProfileResponse403,
        PutV1UsersProfileResponse404,
        PutV1UsersProfileResponse422,
        PutV1UsersProfileResponse429,
        PutV1UsersProfileResponse500,
        PutV1UsersProfileResponse502,
        PutV1UsersProfileResponse503,
        PutV1UsersProfileResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PutV1UsersProfileResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PutV1UsersProfileResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PutV1UsersProfileResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PutV1UsersProfileResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PutV1UsersProfileResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PutV1UsersProfileResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PutV1UsersProfileResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PutV1UsersProfileResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PutV1UsersProfileResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PutV1UsersProfileResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PutV1UsersProfileResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PutV1UsersProfileResponse200,
        PutV1UsersProfileResponse400,
        PutV1UsersProfileResponse401,
        PutV1UsersProfileResponse403,
        PutV1UsersProfileResponse404,
        PutV1UsersProfileResponse422,
        PutV1UsersProfileResponse429,
        PutV1UsersProfileResponse500,
        PutV1UsersProfileResponse502,
        PutV1UsersProfileResponse503,
        PutV1UsersProfileResponse504,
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
    body: PutV1UsersProfileBody,
) -> Response[
    Union[
        PutV1UsersProfileResponse200,
        PutV1UsersProfileResponse400,
        PutV1UsersProfileResponse401,
        PutV1UsersProfileResponse403,
        PutV1UsersProfileResponse404,
        PutV1UsersProfileResponse422,
        PutV1UsersProfileResponse429,
        PutV1UsersProfileResponse500,
        PutV1UsersProfileResponse502,
        PutV1UsersProfileResponse503,
        PutV1UsersProfileResponse504,
    ]
]:
    """Update user profile

     Update user profile.

    Args:
        body (PutV1UsersProfileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1UsersProfileResponse200, PutV1UsersProfileResponse400, PutV1UsersProfileResponse401, PutV1UsersProfileResponse403, PutV1UsersProfileResponse404, PutV1UsersProfileResponse422, PutV1UsersProfileResponse429, PutV1UsersProfileResponse500, PutV1UsersProfileResponse502, PutV1UsersProfileResponse503, PutV1UsersProfileResponse504]]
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
    body: PutV1UsersProfileBody,
) -> Optional[
    Union[
        PutV1UsersProfileResponse200,
        PutV1UsersProfileResponse400,
        PutV1UsersProfileResponse401,
        PutV1UsersProfileResponse403,
        PutV1UsersProfileResponse404,
        PutV1UsersProfileResponse422,
        PutV1UsersProfileResponse429,
        PutV1UsersProfileResponse500,
        PutV1UsersProfileResponse502,
        PutV1UsersProfileResponse503,
        PutV1UsersProfileResponse504,
    ]
]:
    """Update user profile

     Update user profile.

    Args:
        body (PutV1UsersProfileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1UsersProfileResponse200, PutV1UsersProfileResponse400, PutV1UsersProfileResponse401, PutV1UsersProfileResponse403, PutV1UsersProfileResponse404, PutV1UsersProfileResponse422, PutV1UsersProfileResponse429, PutV1UsersProfileResponse500, PutV1UsersProfileResponse502, PutV1UsersProfileResponse503, PutV1UsersProfileResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1UsersProfileBody,
) -> Response[
    Union[
        PutV1UsersProfileResponse200,
        PutV1UsersProfileResponse400,
        PutV1UsersProfileResponse401,
        PutV1UsersProfileResponse403,
        PutV1UsersProfileResponse404,
        PutV1UsersProfileResponse422,
        PutV1UsersProfileResponse429,
        PutV1UsersProfileResponse500,
        PutV1UsersProfileResponse502,
        PutV1UsersProfileResponse503,
        PutV1UsersProfileResponse504,
    ]
]:
    """Update user profile

     Update user profile.

    Args:
        body (PutV1UsersProfileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1UsersProfileResponse200, PutV1UsersProfileResponse400, PutV1UsersProfileResponse401, PutV1UsersProfileResponse403, PutV1UsersProfileResponse404, PutV1UsersProfileResponse422, PutV1UsersProfileResponse429, PutV1UsersProfileResponse500, PutV1UsersProfileResponse502, PutV1UsersProfileResponse503, PutV1UsersProfileResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1UsersProfileBody,
) -> Optional[
    Union[
        PutV1UsersProfileResponse200,
        PutV1UsersProfileResponse400,
        PutV1UsersProfileResponse401,
        PutV1UsersProfileResponse403,
        PutV1UsersProfileResponse404,
        PutV1UsersProfileResponse422,
        PutV1UsersProfileResponse429,
        PutV1UsersProfileResponse500,
        PutV1UsersProfileResponse502,
        PutV1UsersProfileResponse503,
        PutV1UsersProfileResponse504,
    ]
]:
    """Update user profile

     Update user profile.

    Args:
        body (PutV1UsersProfileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1UsersProfileResponse200, PutV1UsersProfileResponse400, PutV1UsersProfileResponse401, PutV1UsersProfileResponse403, PutV1UsersProfileResponse404, PutV1UsersProfileResponse422, PutV1UsersProfileResponse429, PutV1UsersProfileResponse500, PutV1UsersProfileResponse502, PutV1UsersProfileResponse503, PutV1UsersProfileResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
