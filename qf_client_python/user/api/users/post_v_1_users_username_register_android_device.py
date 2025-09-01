from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_users_username_register_android_device_body import (
    PostV1UsersUsernameRegisterAndroidDeviceBody,
)
from ...models.post_v1_users_username_register_android_device_response_200 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse200,
)
from ...models.post_v1_users_username_register_android_device_response_400 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse400,
)
from ...models.post_v1_users_username_register_android_device_response_401 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse401,
)
from ...models.post_v1_users_username_register_android_device_response_403 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse403,
)
from ...models.post_v1_users_username_register_android_device_response_404 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse404,
)
from ...models.post_v1_users_username_register_android_device_response_422 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse422,
)
from ...models.post_v1_users_username_register_android_device_response_429 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse429,
)
from ...models.post_v1_users_username_register_android_device_response_500 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse500,
)
from ...models.post_v1_users_username_register_android_device_response_502 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse502,
)
from ...models.post_v1_users_username_register_android_device_response_503 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse503,
)
from ...models.post_v1_users_username_register_android_device_response_504 import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse504,
)
from ...types import Response


def _get_kwargs(
    username: str,
    *,
    body: PostV1UsersUsernameRegisterAndroidDeviceBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/users/{username}/registerAndroidDevice".format(
            username=username,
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
        PostV1UsersUsernameRegisterAndroidDeviceResponse200,
        PostV1UsersUsernameRegisterAndroidDeviceResponse400,
        PostV1UsersUsernameRegisterAndroidDeviceResponse401,
        PostV1UsersUsernameRegisterAndroidDeviceResponse403,
        PostV1UsersUsernameRegisterAndroidDeviceResponse404,
        PostV1UsersUsernameRegisterAndroidDeviceResponse422,
        PostV1UsersUsernameRegisterAndroidDeviceResponse429,
        PostV1UsersUsernameRegisterAndroidDeviceResponse500,
        PostV1UsersUsernameRegisterAndroidDeviceResponse502,
        PostV1UsersUsernameRegisterAndroidDeviceResponse503,
        PostV1UsersUsernameRegisterAndroidDeviceResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1UsersUsernameRegisterAndroidDeviceResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = PostV1UsersUsernameRegisterAndroidDeviceResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = PostV1UsersUsernameRegisterAndroidDeviceResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = PostV1UsersUsernameRegisterAndroidDeviceResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = PostV1UsersUsernameRegisterAndroidDeviceResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = PostV1UsersUsernameRegisterAndroidDeviceResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = PostV1UsersUsernameRegisterAndroidDeviceResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = PostV1UsersUsernameRegisterAndroidDeviceResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = PostV1UsersUsernameRegisterAndroidDeviceResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = PostV1UsersUsernameRegisterAndroidDeviceResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = PostV1UsersUsernameRegisterAndroidDeviceResponse504.from_dict(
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
        PostV1UsersUsernameRegisterAndroidDeviceResponse200,
        PostV1UsersUsernameRegisterAndroidDeviceResponse400,
        PostV1UsersUsernameRegisterAndroidDeviceResponse401,
        PostV1UsersUsernameRegisterAndroidDeviceResponse403,
        PostV1UsersUsernameRegisterAndroidDeviceResponse404,
        PostV1UsersUsernameRegisterAndroidDeviceResponse422,
        PostV1UsersUsernameRegisterAndroidDeviceResponse429,
        PostV1UsersUsernameRegisterAndroidDeviceResponse500,
        PostV1UsersUsernameRegisterAndroidDeviceResponse502,
        PostV1UsersUsernameRegisterAndroidDeviceResponse503,
        PostV1UsersUsernameRegisterAndroidDeviceResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersUsernameRegisterAndroidDeviceBody,
) -> Response[
    Union[
        PostV1UsersUsernameRegisterAndroidDeviceResponse200,
        PostV1UsersUsernameRegisterAndroidDeviceResponse400,
        PostV1UsersUsernameRegisterAndroidDeviceResponse401,
        PostV1UsersUsernameRegisterAndroidDeviceResponse403,
        PostV1UsersUsernameRegisterAndroidDeviceResponse404,
        PostV1UsersUsernameRegisterAndroidDeviceResponse422,
        PostV1UsersUsernameRegisterAndroidDeviceResponse429,
        PostV1UsersUsernameRegisterAndroidDeviceResponse500,
        PostV1UsersUsernameRegisterAndroidDeviceResponse502,
        PostV1UsersUsernameRegisterAndroidDeviceResponse503,
        PostV1UsersUsernameRegisterAndroidDeviceResponse504,
    ]
]:
    """Register Android device

     Register Android device.

    Args:
        username (str): The username of the user. Example: amerabbas.
        body (PostV1UsersUsernameRegisterAndroidDeviceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1UsersUsernameRegisterAndroidDeviceResponse200, PostV1UsersUsernameRegisterAndroidDeviceResponse400, PostV1UsersUsernameRegisterAndroidDeviceResponse401, PostV1UsersUsernameRegisterAndroidDeviceResponse403, PostV1UsersUsernameRegisterAndroidDeviceResponse404, PostV1UsersUsernameRegisterAndroidDeviceResponse422, PostV1UsersUsernameRegisterAndroidDeviceResponse429, PostV1UsersUsernameRegisterAndroidDeviceResponse500, PostV1UsersUsernameRegisterAndroidDeviceResponse502, PostV1UsersUsernameRegisterAndroidDeviceResponse503, PostV1UsersUsernameRegisterAndroidDeviceResponse504]]
    """

    kwargs = _get_kwargs(
        username=username,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    username: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersUsernameRegisterAndroidDeviceBody,
) -> Optional[
    Union[
        PostV1UsersUsernameRegisterAndroidDeviceResponse200,
        PostV1UsersUsernameRegisterAndroidDeviceResponse400,
        PostV1UsersUsernameRegisterAndroidDeviceResponse401,
        PostV1UsersUsernameRegisterAndroidDeviceResponse403,
        PostV1UsersUsernameRegisterAndroidDeviceResponse404,
        PostV1UsersUsernameRegisterAndroidDeviceResponse422,
        PostV1UsersUsernameRegisterAndroidDeviceResponse429,
        PostV1UsersUsernameRegisterAndroidDeviceResponse500,
        PostV1UsersUsernameRegisterAndroidDeviceResponse502,
        PostV1UsersUsernameRegisterAndroidDeviceResponse503,
        PostV1UsersUsernameRegisterAndroidDeviceResponse504,
    ]
]:
    """Register Android device

     Register Android device.

    Args:
        username (str): The username of the user. Example: amerabbas.
        body (PostV1UsersUsernameRegisterAndroidDeviceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1UsersUsernameRegisterAndroidDeviceResponse200, PostV1UsersUsernameRegisterAndroidDeviceResponse400, PostV1UsersUsernameRegisterAndroidDeviceResponse401, PostV1UsersUsernameRegisterAndroidDeviceResponse403, PostV1UsersUsernameRegisterAndroidDeviceResponse404, PostV1UsersUsernameRegisterAndroidDeviceResponse422, PostV1UsersUsernameRegisterAndroidDeviceResponse429, PostV1UsersUsernameRegisterAndroidDeviceResponse500, PostV1UsersUsernameRegisterAndroidDeviceResponse502, PostV1UsersUsernameRegisterAndroidDeviceResponse503, PostV1UsersUsernameRegisterAndroidDeviceResponse504]
    """

    return sync_detailed(
        username=username,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    username: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersUsernameRegisterAndroidDeviceBody,
) -> Response[
    Union[
        PostV1UsersUsernameRegisterAndroidDeviceResponse200,
        PostV1UsersUsernameRegisterAndroidDeviceResponse400,
        PostV1UsersUsernameRegisterAndroidDeviceResponse401,
        PostV1UsersUsernameRegisterAndroidDeviceResponse403,
        PostV1UsersUsernameRegisterAndroidDeviceResponse404,
        PostV1UsersUsernameRegisterAndroidDeviceResponse422,
        PostV1UsersUsernameRegisterAndroidDeviceResponse429,
        PostV1UsersUsernameRegisterAndroidDeviceResponse500,
        PostV1UsersUsernameRegisterAndroidDeviceResponse502,
        PostV1UsersUsernameRegisterAndroidDeviceResponse503,
        PostV1UsersUsernameRegisterAndroidDeviceResponse504,
    ]
]:
    """Register Android device

     Register Android device.

    Args:
        username (str): The username of the user. Example: amerabbas.
        body (PostV1UsersUsernameRegisterAndroidDeviceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1UsersUsernameRegisterAndroidDeviceResponse200, PostV1UsersUsernameRegisterAndroidDeviceResponse400, PostV1UsersUsernameRegisterAndroidDeviceResponse401, PostV1UsersUsernameRegisterAndroidDeviceResponse403, PostV1UsersUsernameRegisterAndroidDeviceResponse404, PostV1UsersUsernameRegisterAndroidDeviceResponse422, PostV1UsersUsernameRegisterAndroidDeviceResponse429, PostV1UsersUsernameRegisterAndroidDeviceResponse500, PostV1UsersUsernameRegisterAndroidDeviceResponse502, PostV1UsersUsernameRegisterAndroidDeviceResponse503, PostV1UsersUsernameRegisterAndroidDeviceResponse504]]
    """

    kwargs = _get_kwargs(
        username=username,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    username: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1UsersUsernameRegisterAndroidDeviceBody,
) -> Optional[
    Union[
        PostV1UsersUsernameRegisterAndroidDeviceResponse200,
        PostV1UsersUsernameRegisterAndroidDeviceResponse400,
        PostV1UsersUsernameRegisterAndroidDeviceResponse401,
        PostV1UsersUsernameRegisterAndroidDeviceResponse403,
        PostV1UsersUsernameRegisterAndroidDeviceResponse404,
        PostV1UsersUsernameRegisterAndroidDeviceResponse422,
        PostV1UsersUsernameRegisterAndroidDeviceResponse429,
        PostV1UsersUsernameRegisterAndroidDeviceResponse500,
        PostV1UsersUsernameRegisterAndroidDeviceResponse502,
        PostV1UsersUsernameRegisterAndroidDeviceResponse503,
        PostV1UsersUsernameRegisterAndroidDeviceResponse504,
    ]
]:
    """Register Android device

     Register Android device.

    Args:
        username (str): The username of the user. Example: amerabbas.
        body (PostV1UsersUsernameRegisterAndroidDeviceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1UsersUsernameRegisterAndroidDeviceResponse200, PostV1UsersUsernameRegisterAndroidDeviceResponse400, PostV1UsersUsernameRegisterAndroidDeviceResponse401, PostV1UsersUsernameRegisterAndroidDeviceResponse403, PostV1UsersUsernameRegisterAndroidDeviceResponse404, PostV1UsersUsernameRegisterAndroidDeviceResponse422, PostV1UsersUsernameRegisterAndroidDeviceResponse429, PostV1UsersUsernameRegisterAndroidDeviceResponse500, PostV1UsersUsernameRegisterAndroidDeviceResponse502, PostV1UsersUsernameRegisterAndroidDeviceResponse503, PostV1UsersUsernameRegisterAndroidDeviceResponse504]
    """

    return (
        await asyncio_detailed(
            username=username,
            client=client,
            body=body,
        )
    ).parsed
