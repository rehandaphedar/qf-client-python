from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_streaks_current_streak_days_response_200 import (
    GetV1StreaksCurrentStreakDaysResponse200,
)
from ...models.get_v1_streaks_current_streak_days_response_400 import (
    GetV1StreaksCurrentStreakDaysResponse400,
)
from ...models.get_v1_streaks_current_streak_days_response_401 import (
    GetV1StreaksCurrentStreakDaysResponse401,
)
from ...models.get_v1_streaks_current_streak_days_response_403 import (
    GetV1StreaksCurrentStreakDaysResponse403,
)
from ...models.get_v1_streaks_current_streak_days_response_404 import (
    GetV1StreaksCurrentStreakDaysResponse404,
)
from ...models.get_v1_streaks_current_streak_days_response_422 import (
    GetV1StreaksCurrentStreakDaysResponse422,
)
from ...models.get_v1_streaks_current_streak_days_response_429 import (
    GetV1StreaksCurrentStreakDaysResponse429,
)
from ...models.get_v1_streaks_current_streak_days_response_500 import (
    GetV1StreaksCurrentStreakDaysResponse500,
)
from ...models.get_v1_streaks_current_streak_days_response_502 import (
    GetV1StreaksCurrentStreakDaysResponse502,
)
from ...models.get_v1_streaks_current_streak_days_response_503 import (
    GetV1StreaksCurrentStreakDaysResponse503,
)
from ...models.get_v1_streaks_current_streak_days_response_504 import (
    GetV1StreaksCurrentStreakDaysResponse504,
)
from ...models.get_v1_streaks_current_streak_days_type import (
    GetV1StreaksCurrentStreakDaysType,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    type_: GetV1StreaksCurrentStreakDaysType,
    x_timezone: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_timezone, Unset):
        headers["x-timezone"] = x_timezone

    params: dict[str, Any] = {}

    json_type_ = type_.value
    params["type"] = json_type_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/streaks/current-streak-days",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1StreaksCurrentStreakDaysResponse200,
        GetV1StreaksCurrentStreakDaysResponse400,
        GetV1StreaksCurrentStreakDaysResponse401,
        GetV1StreaksCurrentStreakDaysResponse403,
        GetV1StreaksCurrentStreakDaysResponse404,
        GetV1StreaksCurrentStreakDaysResponse422,
        GetV1StreaksCurrentStreakDaysResponse429,
        GetV1StreaksCurrentStreakDaysResponse500,
        GetV1StreaksCurrentStreakDaysResponse502,
        GetV1StreaksCurrentStreakDaysResponse503,
        GetV1StreaksCurrentStreakDaysResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1StreaksCurrentStreakDaysResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = GetV1StreaksCurrentStreakDaysResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = GetV1StreaksCurrentStreakDaysResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = GetV1StreaksCurrentStreakDaysResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = GetV1StreaksCurrentStreakDaysResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = GetV1StreaksCurrentStreakDaysResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = GetV1StreaksCurrentStreakDaysResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = GetV1StreaksCurrentStreakDaysResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = GetV1StreaksCurrentStreakDaysResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = GetV1StreaksCurrentStreakDaysResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = GetV1StreaksCurrentStreakDaysResponse504.from_dict(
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
        GetV1StreaksCurrentStreakDaysResponse200,
        GetV1StreaksCurrentStreakDaysResponse400,
        GetV1StreaksCurrentStreakDaysResponse401,
        GetV1StreaksCurrentStreakDaysResponse403,
        GetV1StreaksCurrentStreakDaysResponse404,
        GetV1StreaksCurrentStreakDaysResponse422,
        GetV1StreaksCurrentStreakDaysResponse429,
        GetV1StreaksCurrentStreakDaysResponse500,
        GetV1StreaksCurrentStreakDaysResponse502,
        GetV1StreaksCurrentStreakDaysResponse503,
        GetV1StreaksCurrentStreakDaysResponse504,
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
    type_: GetV1StreaksCurrentStreakDaysType,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1StreaksCurrentStreakDaysResponse200,
        GetV1StreaksCurrentStreakDaysResponse400,
        GetV1StreaksCurrentStreakDaysResponse401,
        GetV1StreaksCurrentStreakDaysResponse403,
        GetV1StreaksCurrentStreakDaysResponse404,
        GetV1StreaksCurrentStreakDaysResponse422,
        GetV1StreaksCurrentStreakDaysResponse429,
        GetV1StreaksCurrentStreakDaysResponse500,
        GetV1StreaksCurrentStreakDaysResponse502,
        GetV1StreaksCurrentStreakDaysResponse503,
        GetV1StreaksCurrentStreakDaysResponse504,
    ]
]:
    """Get current streak days

     Get current active streak days.

    Args:
        type_ (GetV1StreaksCurrentStreakDaysType): The type of the streak Example: QURAN.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1StreaksCurrentStreakDaysResponse200, GetV1StreaksCurrentStreakDaysResponse400, GetV1StreaksCurrentStreakDaysResponse401, GetV1StreaksCurrentStreakDaysResponse403, GetV1StreaksCurrentStreakDaysResponse404, GetV1StreaksCurrentStreakDaysResponse422, GetV1StreaksCurrentStreakDaysResponse429, GetV1StreaksCurrentStreakDaysResponse500, GetV1StreaksCurrentStreakDaysResponse502, GetV1StreaksCurrentStreakDaysResponse503, GetV1StreaksCurrentStreakDaysResponse504]]
    """

    kwargs = _get_kwargs(
        type_=type_,
        x_timezone=x_timezone,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    type_: GetV1StreaksCurrentStreakDaysType,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1StreaksCurrentStreakDaysResponse200,
        GetV1StreaksCurrentStreakDaysResponse400,
        GetV1StreaksCurrentStreakDaysResponse401,
        GetV1StreaksCurrentStreakDaysResponse403,
        GetV1StreaksCurrentStreakDaysResponse404,
        GetV1StreaksCurrentStreakDaysResponse422,
        GetV1StreaksCurrentStreakDaysResponse429,
        GetV1StreaksCurrentStreakDaysResponse500,
        GetV1StreaksCurrentStreakDaysResponse502,
        GetV1StreaksCurrentStreakDaysResponse503,
        GetV1StreaksCurrentStreakDaysResponse504,
    ]
]:
    """Get current streak days

     Get current active streak days.

    Args:
        type_ (GetV1StreaksCurrentStreakDaysType): The type of the streak Example: QURAN.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1StreaksCurrentStreakDaysResponse200, GetV1StreaksCurrentStreakDaysResponse400, GetV1StreaksCurrentStreakDaysResponse401, GetV1StreaksCurrentStreakDaysResponse403, GetV1StreaksCurrentStreakDaysResponse404, GetV1StreaksCurrentStreakDaysResponse422, GetV1StreaksCurrentStreakDaysResponse429, GetV1StreaksCurrentStreakDaysResponse500, GetV1StreaksCurrentStreakDaysResponse502, GetV1StreaksCurrentStreakDaysResponse503, GetV1StreaksCurrentStreakDaysResponse504]
    """

    return sync_detailed(
        client=client,
        type_=type_,
        x_timezone=x_timezone,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    type_: GetV1StreaksCurrentStreakDaysType,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1StreaksCurrentStreakDaysResponse200,
        GetV1StreaksCurrentStreakDaysResponse400,
        GetV1StreaksCurrentStreakDaysResponse401,
        GetV1StreaksCurrentStreakDaysResponse403,
        GetV1StreaksCurrentStreakDaysResponse404,
        GetV1StreaksCurrentStreakDaysResponse422,
        GetV1StreaksCurrentStreakDaysResponse429,
        GetV1StreaksCurrentStreakDaysResponse500,
        GetV1StreaksCurrentStreakDaysResponse502,
        GetV1StreaksCurrentStreakDaysResponse503,
        GetV1StreaksCurrentStreakDaysResponse504,
    ]
]:
    """Get current streak days

     Get current active streak days.

    Args:
        type_ (GetV1StreaksCurrentStreakDaysType): The type of the streak Example: QURAN.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1StreaksCurrentStreakDaysResponse200, GetV1StreaksCurrentStreakDaysResponse400, GetV1StreaksCurrentStreakDaysResponse401, GetV1StreaksCurrentStreakDaysResponse403, GetV1StreaksCurrentStreakDaysResponse404, GetV1StreaksCurrentStreakDaysResponse422, GetV1StreaksCurrentStreakDaysResponse429, GetV1StreaksCurrentStreakDaysResponse500, GetV1StreaksCurrentStreakDaysResponse502, GetV1StreaksCurrentStreakDaysResponse503, GetV1StreaksCurrentStreakDaysResponse504]]
    """

    kwargs = _get_kwargs(
        type_=type_,
        x_timezone=x_timezone,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    type_: GetV1StreaksCurrentStreakDaysType,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1StreaksCurrentStreakDaysResponse200,
        GetV1StreaksCurrentStreakDaysResponse400,
        GetV1StreaksCurrentStreakDaysResponse401,
        GetV1StreaksCurrentStreakDaysResponse403,
        GetV1StreaksCurrentStreakDaysResponse404,
        GetV1StreaksCurrentStreakDaysResponse422,
        GetV1StreaksCurrentStreakDaysResponse429,
        GetV1StreaksCurrentStreakDaysResponse500,
        GetV1StreaksCurrentStreakDaysResponse502,
        GetV1StreaksCurrentStreakDaysResponse503,
        GetV1StreaksCurrentStreakDaysResponse504,
    ]
]:
    """Get current streak days

     Get current active streak days.

    Args:
        type_ (GetV1StreaksCurrentStreakDaysType): The type of the streak Example: QURAN.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1StreaksCurrentStreakDaysResponse200, GetV1StreaksCurrentStreakDaysResponse400, GetV1StreaksCurrentStreakDaysResponse401, GetV1StreaksCurrentStreakDaysResponse403, GetV1StreaksCurrentStreakDaysResponse404, GetV1StreaksCurrentStreakDaysResponse422, GetV1StreaksCurrentStreakDaysResponse429, GetV1StreaksCurrentStreakDaysResponse500, GetV1StreaksCurrentStreakDaysResponse502, GetV1StreaksCurrentStreakDaysResponse503, GetV1StreaksCurrentStreakDaysResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            type_=type_,
            x_timezone=x_timezone,
        )
    ).parsed
