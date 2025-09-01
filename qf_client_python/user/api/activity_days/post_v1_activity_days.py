from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_activity_days_quran import PostV1ActivityDaysQURAN
from ...models.post_v1_activity_days_response_200 import PostV1ActivityDaysResponse200
from ...models.post_v1_activity_days_response_400 import PostV1ActivityDaysResponse400
from ...models.post_v1_activity_days_response_401 import PostV1ActivityDaysResponse401
from ...models.post_v1_activity_days_response_403 import PostV1ActivityDaysResponse403
from ...models.post_v1_activity_days_response_404 import PostV1ActivityDaysResponse404
from ...models.post_v1_activity_days_response_422 import PostV1ActivityDaysResponse422
from ...models.post_v1_activity_days_response_429 import PostV1ActivityDaysResponse429
from ...models.post_v1_activity_days_response_500 import PostV1ActivityDaysResponse500
from ...models.post_v1_activity_days_response_502 import PostV1ActivityDaysResponse502
from ...models.post_v1_activity_days_response_503 import PostV1ActivityDaysResponse503
from ...models.post_v1_activity_days_response_504 import PostV1ActivityDaysResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: "PostV1ActivityDaysQURAN",
    x_timezone: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_timezone, Unset):
        headers["x-timezone"] = x_timezone

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/activity-days/",
    }

    _kwargs["json"]: dict[str, Any]
    if isinstance(body, PostV1ActivityDaysQURAN):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1ActivityDaysResponse200,
        PostV1ActivityDaysResponse400,
        PostV1ActivityDaysResponse401,
        PostV1ActivityDaysResponse403,
        PostV1ActivityDaysResponse404,
        PostV1ActivityDaysResponse422,
        PostV1ActivityDaysResponse429,
        PostV1ActivityDaysResponse500,
        PostV1ActivityDaysResponse502,
        PostV1ActivityDaysResponse503,
        PostV1ActivityDaysResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1ActivityDaysResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1ActivityDaysResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1ActivityDaysResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1ActivityDaysResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1ActivityDaysResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1ActivityDaysResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1ActivityDaysResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1ActivityDaysResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1ActivityDaysResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1ActivityDaysResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1ActivityDaysResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1ActivityDaysResponse200,
        PostV1ActivityDaysResponse400,
        PostV1ActivityDaysResponse401,
        PostV1ActivityDaysResponse403,
        PostV1ActivityDaysResponse404,
        PostV1ActivityDaysResponse422,
        PostV1ActivityDaysResponse429,
        PostV1ActivityDaysResponse500,
        PostV1ActivityDaysResponse502,
        PostV1ActivityDaysResponse503,
        PostV1ActivityDaysResponse504,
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
    body: "PostV1ActivityDaysQURAN",
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        PostV1ActivityDaysResponse200,
        PostV1ActivityDaysResponse400,
        PostV1ActivityDaysResponse401,
        PostV1ActivityDaysResponse403,
        PostV1ActivityDaysResponse404,
        PostV1ActivityDaysResponse422,
        PostV1ActivityDaysResponse429,
        PostV1ActivityDaysResponse500,
        PostV1ActivityDaysResponse502,
        PostV1ActivityDaysResponse503,
        PostV1ActivityDaysResponse504,
    ]
]:
    """Add/update activity day

     Add or update an activity day.

    Args:
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.
        body ('PostV1ActivityDaysQURAN'):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1ActivityDaysResponse200, PostV1ActivityDaysResponse400, PostV1ActivityDaysResponse401, PostV1ActivityDaysResponse403, PostV1ActivityDaysResponse404, PostV1ActivityDaysResponse422, PostV1ActivityDaysResponse429, PostV1ActivityDaysResponse500, PostV1ActivityDaysResponse502, PostV1ActivityDaysResponse503, PostV1ActivityDaysResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
        x_timezone=x_timezone,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: "PostV1ActivityDaysQURAN",
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        PostV1ActivityDaysResponse200,
        PostV1ActivityDaysResponse400,
        PostV1ActivityDaysResponse401,
        PostV1ActivityDaysResponse403,
        PostV1ActivityDaysResponse404,
        PostV1ActivityDaysResponse422,
        PostV1ActivityDaysResponse429,
        PostV1ActivityDaysResponse500,
        PostV1ActivityDaysResponse502,
        PostV1ActivityDaysResponse503,
        PostV1ActivityDaysResponse504,
    ]
]:
    """Add/update activity day

     Add or update an activity day.

    Args:
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.
        body ('PostV1ActivityDaysQURAN'):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1ActivityDaysResponse200, PostV1ActivityDaysResponse400, PostV1ActivityDaysResponse401, PostV1ActivityDaysResponse403, PostV1ActivityDaysResponse404, PostV1ActivityDaysResponse422, PostV1ActivityDaysResponse429, PostV1ActivityDaysResponse500, PostV1ActivityDaysResponse502, PostV1ActivityDaysResponse503, PostV1ActivityDaysResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
        x_timezone=x_timezone,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: "PostV1ActivityDaysQURAN",
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        PostV1ActivityDaysResponse200,
        PostV1ActivityDaysResponse400,
        PostV1ActivityDaysResponse401,
        PostV1ActivityDaysResponse403,
        PostV1ActivityDaysResponse404,
        PostV1ActivityDaysResponse422,
        PostV1ActivityDaysResponse429,
        PostV1ActivityDaysResponse500,
        PostV1ActivityDaysResponse502,
        PostV1ActivityDaysResponse503,
        PostV1ActivityDaysResponse504,
    ]
]:
    """Add/update activity day

     Add or update an activity day.

    Args:
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.
        body ('PostV1ActivityDaysQURAN'):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1ActivityDaysResponse200, PostV1ActivityDaysResponse400, PostV1ActivityDaysResponse401, PostV1ActivityDaysResponse403, PostV1ActivityDaysResponse404, PostV1ActivityDaysResponse422, PostV1ActivityDaysResponse429, PostV1ActivityDaysResponse500, PostV1ActivityDaysResponse502, PostV1ActivityDaysResponse503, PostV1ActivityDaysResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
        x_timezone=x_timezone,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: "PostV1ActivityDaysQURAN",
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        PostV1ActivityDaysResponse200,
        PostV1ActivityDaysResponse400,
        PostV1ActivityDaysResponse401,
        PostV1ActivityDaysResponse403,
        PostV1ActivityDaysResponse404,
        PostV1ActivityDaysResponse422,
        PostV1ActivityDaysResponse429,
        PostV1ActivityDaysResponse500,
        PostV1ActivityDaysResponse502,
        PostV1ActivityDaysResponse503,
        PostV1ActivityDaysResponse504,
    ]
]:
    """Add/update activity day

     Add or update an activity day.

    Args:
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.
        body ('PostV1ActivityDaysQURAN'):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1ActivityDaysResponse200, PostV1ActivityDaysResponse400, PostV1ActivityDaysResponse401, PostV1ActivityDaysResponse403, PostV1ActivityDaysResponse404, PostV1ActivityDaysResponse422, PostV1ActivityDaysResponse429, PostV1ActivityDaysResponse500, PostV1ActivityDaysResponse502, PostV1ActivityDaysResponse503, PostV1ActivityDaysResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_timezone=x_timezone,
        )
    ).parsed
