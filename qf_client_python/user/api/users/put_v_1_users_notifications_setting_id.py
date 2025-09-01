from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.put_v1_users_notifications_setting_id_body import (
    PutV1UsersNotificationsSettingIdBody,
)
from ...models.put_v1_users_notifications_setting_id_response_200 import (
    PutV1UsersNotificationsSettingIdResponse200,
)
from ...models.put_v1_users_notifications_setting_id_response_400 import (
    PutV1UsersNotificationsSettingIdResponse400,
)
from ...models.put_v1_users_notifications_setting_id_response_401 import (
    PutV1UsersNotificationsSettingIdResponse401,
)
from ...models.put_v1_users_notifications_setting_id_response_403 import (
    PutV1UsersNotificationsSettingIdResponse403,
)
from ...models.put_v1_users_notifications_setting_id_response_404 import (
    PutV1UsersNotificationsSettingIdResponse404,
)
from ...models.put_v1_users_notifications_setting_id_response_422 import (
    PutV1UsersNotificationsSettingIdResponse422,
)
from ...models.put_v1_users_notifications_setting_id_response_429 import (
    PutV1UsersNotificationsSettingIdResponse429,
)
from ...models.put_v1_users_notifications_setting_id_response_500 import (
    PutV1UsersNotificationsSettingIdResponse500,
)
from ...models.put_v1_users_notifications_setting_id_response_502 import (
    PutV1UsersNotificationsSettingIdResponse502,
)
from ...models.put_v1_users_notifications_setting_id_response_503 import (
    PutV1UsersNotificationsSettingIdResponse503,
)
from ...models.put_v1_users_notifications_setting_id_response_504 import (
    PutV1UsersNotificationsSettingIdResponse504,
)
from ...types import Response


def _get_kwargs(
    setting_id: str,
    *,
    body: PutV1UsersNotificationsSettingIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/users/notifications/{setting_id}".format(
            setting_id=setting_id,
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
        PutV1UsersNotificationsSettingIdResponse200,
        PutV1UsersNotificationsSettingIdResponse400,
        PutV1UsersNotificationsSettingIdResponse401,
        PutV1UsersNotificationsSettingIdResponse403,
        PutV1UsersNotificationsSettingIdResponse404,
        PutV1UsersNotificationsSettingIdResponse422,
        PutV1UsersNotificationsSettingIdResponse429,
        PutV1UsersNotificationsSettingIdResponse500,
        PutV1UsersNotificationsSettingIdResponse502,
        PutV1UsersNotificationsSettingIdResponse503,
        PutV1UsersNotificationsSettingIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PutV1UsersNotificationsSettingIdResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = PutV1UsersNotificationsSettingIdResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = PutV1UsersNotificationsSettingIdResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = PutV1UsersNotificationsSettingIdResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = PutV1UsersNotificationsSettingIdResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = PutV1UsersNotificationsSettingIdResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = PutV1UsersNotificationsSettingIdResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = PutV1UsersNotificationsSettingIdResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = PutV1UsersNotificationsSettingIdResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = PutV1UsersNotificationsSettingIdResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = PutV1UsersNotificationsSettingIdResponse504.from_dict(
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
        PutV1UsersNotificationsSettingIdResponse200,
        PutV1UsersNotificationsSettingIdResponse400,
        PutV1UsersNotificationsSettingIdResponse401,
        PutV1UsersNotificationsSettingIdResponse403,
        PutV1UsersNotificationsSettingIdResponse404,
        PutV1UsersNotificationsSettingIdResponse422,
        PutV1UsersNotificationsSettingIdResponse429,
        PutV1UsersNotificationsSettingIdResponse500,
        PutV1UsersNotificationsSettingIdResponse502,
        PutV1UsersNotificationsSettingIdResponse503,
        PutV1UsersNotificationsSettingIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    setting_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1UsersNotificationsSettingIdBody,
) -> Response[
    Union[
        PutV1UsersNotificationsSettingIdResponse200,
        PutV1UsersNotificationsSettingIdResponse400,
        PutV1UsersNotificationsSettingIdResponse401,
        PutV1UsersNotificationsSettingIdResponse403,
        PutV1UsersNotificationsSettingIdResponse404,
        PutV1UsersNotificationsSettingIdResponse422,
        PutV1UsersNotificationsSettingIdResponse429,
        PutV1UsersNotificationsSettingIdResponse500,
        PutV1UsersNotificationsSettingIdResponse502,
        PutV1UsersNotificationsSettingIdResponse503,
        PutV1UsersNotificationsSettingIdResponse504,
    ]
]:
    """Update user notification settings

     Update user notification settings.

    Args:
        setting_id (str): The id of the notification settings to be updated. Example: 2159.
        body (PutV1UsersNotificationsSettingIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1UsersNotificationsSettingIdResponse200, PutV1UsersNotificationsSettingIdResponse400, PutV1UsersNotificationsSettingIdResponse401, PutV1UsersNotificationsSettingIdResponse403, PutV1UsersNotificationsSettingIdResponse404, PutV1UsersNotificationsSettingIdResponse422, PutV1UsersNotificationsSettingIdResponse429, PutV1UsersNotificationsSettingIdResponse500, PutV1UsersNotificationsSettingIdResponse502, PutV1UsersNotificationsSettingIdResponse503, PutV1UsersNotificationsSettingIdResponse504]]
    """

    kwargs = _get_kwargs(
        setting_id=setting_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    setting_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1UsersNotificationsSettingIdBody,
) -> Optional[
    Union[
        PutV1UsersNotificationsSettingIdResponse200,
        PutV1UsersNotificationsSettingIdResponse400,
        PutV1UsersNotificationsSettingIdResponse401,
        PutV1UsersNotificationsSettingIdResponse403,
        PutV1UsersNotificationsSettingIdResponse404,
        PutV1UsersNotificationsSettingIdResponse422,
        PutV1UsersNotificationsSettingIdResponse429,
        PutV1UsersNotificationsSettingIdResponse500,
        PutV1UsersNotificationsSettingIdResponse502,
        PutV1UsersNotificationsSettingIdResponse503,
        PutV1UsersNotificationsSettingIdResponse504,
    ]
]:
    """Update user notification settings

     Update user notification settings.

    Args:
        setting_id (str): The id of the notification settings to be updated. Example: 2159.
        body (PutV1UsersNotificationsSettingIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1UsersNotificationsSettingIdResponse200, PutV1UsersNotificationsSettingIdResponse400, PutV1UsersNotificationsSettingIdResponse401, PutV1UsersNotificationsSettingIdResponse403, PutV1UsersNotificationsSettingIdResponse404, PutV1UsersNotificationsSettingIdResponse422, PutV1UsersNotificationsSettingIdResponse429, PutV1UsersNotificationsSettingIdResponse500, PutV1UsersNotificationsSettingIdResponse502, PutV1UsersNotificationsSettingIdResponse503, PutV1UsersNotificationsSettingIdResponse504]
    """

    return sync_detailed(
        setting_id=setting_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    setting_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1UsersNotificationsSettingIdBody,
) -> Response[
    Union[
        PutV1UsersNotificationsSettingIdResponse200,
        PutV1UsersNotificationsSettingIdResponse400,
        PutV1UsersNotificationsSettingIdResponse401,
        PutV1UsersNotificationsSettingIdResponse403,
        PutV1UsersNotificationsSettingIdResponse404,
        PutV1UsersNotificationsSettingIdResponse422,
        PutV1UsersNotificationsSettingIdResponse429,
        PutV1UsersNotificationsSettingIdResponse500,
        PutV1UsersNotificationsSettingIdResponse502,
        PutV1UsersNotificationsSettingIdResponse503,
        PutV1UsersNotificationsSettingIdResponse504,
    ]
]:
    """Update user notification settings

     Update user notification settings.

    Args:
        setting_id (str): The id of the notification settings to be updated. Example: 2159.
        body (PutV1UsersNotificationsSettingIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1UsersNotificationsSettingIdResponse200, PutV1UsersNotificationsSettingIdResponse400, PutV1UsersNotificationsSettingIdResponse401, PutV1UsersNotificationsSettingIdResponse403, PutV1UsersNotificationsSettingIdResponse404, PutV1UsersNotificationsSettingIdResponse422, PutV1UsersNotificationsSettingIdResponse429, PutV1UsersNotificationsSettingIdResponse500, PutV1UsersNotificationsSettingIdResponse502, PutV1UsersNotificationsSettingIdResponse503, PutV1UsersNotificationsSettingIdResponse504]]
    """

    kwargs = _get_kwargs(
        setting_id=setting_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    setting_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1UsersNotificationsSettingIdBody,
) -> Optional[
    Union[
        PutV1UsersNotificationsSettingIdResponse200,
        PutV1UsersNotificationsSettingIdResponse400,
        PutV1UsersNotificationsSettingIdResponse401,
        PutV1UsersNotificationsSettingIdResponse403,
        PutV1UsersNotificationsSettingIdResponse404,
        PutV1UsersNotificationsSettingIdResponse422,
        PutV1UsersNotificationsSettingIdResponse429,
        PutV1UsersNotificationsSettingIdResponse500,
        PutV1UsersNotificationsSettingIdResponse502,
        PutV1UsersNotificationsSettingIdResponse503,
        PutV1UsersNotificationsSettingIdResponse504,
    ]
]:
    """Update user notification settings

     Update user notification settings.

    Args:
        setting_id (str): The id of the notification settings to be updated. Example: 2159.
        body (PutV1UsersNotificationsSettingIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1UsersNotificationsSettingIdResponse200, PutV1UsersNotificationsSettingIdResponse400, PutV1UsersNotificationsSettingIdResponse401, PutV1UsersNotificationsSettingIdResponse403, PutV1UsersNotificationsSettingIdResponse404, PutV1UsersNotificationsSettingIdResponse422, PutV1UsersNotificationsSettingIdResponse429, PutV1UsersNotificationsSettingIdResponse500, PutV1UsersNotificationsSettingIdResponse502, PutV1UsersNotificationsSettingIdResponse503, PutV1UsersNotificationsSettingIdResponse504]
    """

    return (
        await asyncio_detailed(
            setting_id=setting_id,
            client=client,
            body=body,
        )
    ).parsed
