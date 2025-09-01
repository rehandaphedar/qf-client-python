from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_activity_days_estimate_reading_time_response_200 import (
    GetV1ActivityDaysEstimateReadingTimeResponse200,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_400 import (
    GetV1ActivityDaysEstimateReadingTimeResponse400,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_401 import (
    GetV1ActivityDaysEstimateReadingTimeResponse401,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_403 import (
    GetV1ActivityDaysEstimateReadingTimeResponse403,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_404 import (
    GetV1ActivityDaysEstimateReadingTimeResponse404,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_422 import (
    GetV1ActivityDaysEstimateReadingTimeResponse422,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_429 import (
    GetV1ActivityDaysEstimateReadingTimeResponse429,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_500 import (
    GetV1ActivityDaysEstimateReadingTimeResponse500,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_502 import (
    GetV1ActivityDaysEstimateReadingTimeResponse502,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_503 import (
    GetV1ActivityDaysEstimateReadingTimeResponse503,
)
from ...models.get_v1_activity_days_estimate_reading_time_response_504 import (
    GetV1ActivityDaysEstimateReadingTimeResponse504,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    ranges: str,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["ranges"] = ranges

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/activity-days/estimate-reading-time",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1ActivityDaysEstimateReadingTimeResponse200,
        GetV1ActivityDaysEstimateReadingTimeResponse400,
        GetV1ActivityDaysEstimateReadingTimeResponse401,
        GetV1ActivityDaysEstimateReadingTimeResponse403,
        GetV1ActivityDaysEstimateReadingTimeResponse404,
        GetV1ActivityDaysEstimateReadingTimeResponse422,
        GetV1ActivityDaysEstimateReadingTimeResponse429,
        GetV1ActivityDaysEstimateReadingTimeResponse500,
        GetV1ActivityDaysEstimateReadingTimeResponse502,
        GetV1ActivityDaysEstimateReadingTimeResponse503,
        GetV1ActivityDaysEstimateReadingTimeResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1ActivityDaysEstimateReadingTimeResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = GetV1ActivityDaysEstimateReadingTimeResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = GetV1ActivityDaysEstimateReadingTimeResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = GetV1ActivityDaysEstimateReadingTimeResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = GetV1ActivityDaysEstimateReadingTimeResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = GetV1ActivityDaysEstimateReadingTimeResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = GetV1ActivityDaysEstimateReadingTimeResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = GetV1ActivityDaysEstimateReadingTimeResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = GetV1ActivityDaysEstimateReadingTimeResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = GetV1ActivityDaysEstimateReadingTimeResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = GetV1ActivityDaysEstimateReadingTimeResponse504.from_dict(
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
        GetV1ActivityDaysEstimateReadingTimeResponse200,
        GetV1ActivityDaysEstimateReadingTimeResponse400,
        GetV1ActivityDaysEstimateReadingTimeResponse401,
        GetV1ActivityDaysEstimateReadingTimeResponse403,
        GetV1ActivityDaysEstimateReadingTimeResponse404,
        GetV1ActivityDaysEstimateReadingTimeResponse422,
        GetV1ActivityDaysEstimateReadingTimeResponse429,
        GetV1ActivityDaysEstimateReadingTimeResponse500,
        GetV1ActivityDaysEstimateReadingTimeResponse502,
        GetV1ActivityDaysEstimateReadingTimeResponse503,
        GetV1ActivityDaysEstimateReadingTimeResponse504,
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
    ranges: str,
) -> Response[
    Union[
        GetV1ActivityDaysEstimateReadingTimeResponse200,
        GetV1ActivityDaysEstimateReadingTimeResponse400,
        GetV1ActivityDaysEstimateReadingTimeResponse401,
        GetV1ActivityDaysEstimateReadingTimeResponse403,
        GetV1ActivityDaysEstimateReadingTimeResponse404,
        GetV1ActivityDaysEstimateReadingTimeResponse422,
        GetV1ActivityDaysEstimateReadingTimeResponse429,
        GetV1ActivityDaysEstimateReadingTimeResponse500,
        GetV1ActivityDaysEstimateReadingTimeResponse502,
        GetV1ActivityDaysEstimateReadingTimeResponse503,
        GetV1ActivityDaysEstimateReadingTimeResponse504,
    ]
]:
    """Estimate reading time

     Estimate the number of seconds it would take to read a range. We estimate it based on the average
    reading speed we have collected on quran.com.

    Args:
        ranges (str): a comma separated string of Ayah ranges e.g. 1:1-1:2 Example: 1:1-1:2.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1ActivityDaysEstimateReadingTimeResponse200, GetV1ActivityDaysEstimateReadingTimeResponse400, GetV1ActivityDaysEstimateReadingTimeResponse401, GetV1ActivityDaysEstimateReadingTimeResponse403, GetV1ActivityDaysEstimateReadingTimeResponse404, GetV1ActivityDaysEstimateReadingTimeResponse422, GetV1ActivityDaysEstimateReadingTimeResponse429, GetV1ActivityDaysEstimateReadingTimeResponse500, GetV1ActivityDaysEstimateReadingTimeResponse502, GetV1ActivityDaysEstimateReadingTimeResponse503, GetV1ActivityDaysEstimateReadingTimeResponse504]]
    """

    kwargs = _get_kwargs(
        ranges=ranges,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    ranges: str,
) -> Optional[
    Union[
        GetV1ActivityDaysEstimateReadingTimeResponse200,
        GetV1ActivityDaysEstimateReadingTimeResponse400,
        GetV1ActivityDaysEstimateReadingTimeResponse401,
        GetV1ActivityDaysEstimateReadingTimeResponse403,
        GetV1ActivityDaysEstimateReadingTimeResponse404,
        GetV1ActivityDaysEstimateReadingTimeResponse422,
        GetV1ActivityDaysEstimateReadingTimeResponse429,
        GetV1ActivityDaysEstimateReadingTimeResponse500,
        GetV1ActivityDaysEstimateReadingTimeResponse502,
        GetV1ActivityDaysEstimateReadingTimeResponse503,
        GetV1ActivityDaysEstimateReadingTimeResponse504,
    ]
]:
    """Estimate reading time

     Estimate the number of seconds it would take to read a range. We estimate it based on the average
    reading speed we have collected on quran.com.

    Args:
        ranges (str): a comma separated string of Ayah ranges e.g. 1:1-1:2 Example: 1:1-1:2.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1ActivityDaysEstimateReadingTimeResponse200, GetV1ActivityDaysEstimateReadingTimeResponse400, GetV1ActivityDaysEstimateReadingTimeResponse401, GetV1ActivityDaysEstimateReadingTimeResponse403, GetV1ActivityDaysEstimateReadingTimeResponse404, GetV1ActivityDaysEstimateReadingTimeResponse422, GetV1ActivityDaysEstimateReadingTimeResponse429, GetV1ActivityDaysEstimateReadingTimeResponse500, GetV1ActivityDaysEstimateReadingTimeResponse502, GetV1ActivityDaysEstimateReadingTimeResponse503, GetV1ActivityDaysEstimateReadingTimeResponse504]
    """

    return sync_detailed(
        client=client,
        ranges=ranges,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    ranges: str,
) -> Response[
    Union[
        GetV1ActivityDaysEstimateReadingTimeResponse200,
        GetV1ActivityDaysEstimateReadingTimeResponse400,
        GetV1ActivityDaysEstimateReadingTimeResponse401,
        GetV1ActivityDaysEstimateReadingTimeResponse403,
        GetV1ActivityDaysEstimateReadingTimeResponse404,
        GetV1ActivityDaysEstimateReadingTimeResponse422,
        GetV1ActivityDaysEstimateReadingTimeResponse429,
        GetV1ActivityDaysEstimateReadingTimeResponse500,
        GetV1ActivityDaysEstimateReadingTimeResponse502,
        GetV1ActivityDaysEstimateReadingTimeResponse503,
        GetV1ActivityDaysEstimateReadingTimeResponse504,
    ]
]:
    """Estimate reading time

     Estimate the number of seconds it would take to read a range. We estimate it based on the average
    reading speed we have collected on quran.com.

    Args:
        ranges (str): a comma separated string of Ayah ranges e.g. 1:1-1:2 Example: 1:1-1:2.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1ActivityDaysEstimateReadingTimeResponse200, GetV1ActivityDaysEstimateReadingTimeResponse400, GetV1ActivityDaysEstimateReadingTimeResponse401, GetV1ActivityDaysEstimateReadingTimeResponse403, GetV1ActivityDaysEstimateReadingTimeResponse404, GetV1ActivityDaysEstimateReadingTimeResponse422, GetV1ActivityDaysEstimateReadingTimeResponse429, GetV1ActivityDaysEstimateReadingTimeResponse500, GetV1ActivityDaysEstimateReadingTimeResponse502, GetV1ActivityDaysEstimateReadingTimeResponse503, GetV1ActivityDaysEstimateReadingTimeResponse504]]
    """

    kwargs = _get_kwargs(
        ranges=ranges,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    ranges: str,
) -> Optional[
    Union[
        GetV1ActivityDaysEstimateReadingTimeResponse200,
        GetV1ActivityDaysEstimateReadingTimeResponse400,
        GetV1ActivityDaysEstimateReadingTimeResponse401,
        GetV1ActivityDaysEstimateReadingTimeResponse403,
        GetV1ActivityDaysEstimateReadingTimeResponse404,
        GetV1ActivityDaysEstimateReadingTimeResponse422,
        GetV1ActivityDaysEstimateReadingTimeResponse429,
        GetV1ActivityDaysEstimateReadingTimeResponse500,
        GetV1ActivityDaysEstimateReadingTimeResponse502,
        GetV1ActivityDaysEstimateReadingTimeResponse503,
        GetV1ActivityDaysEstimateReadingTimeResponse504,
    ]
]:
    """Estimate reading time

     Estimate the number of seconds it would take to read a range. We estimate it based on the average
    reading speed we have collected on quran.com.

    Args:
        ranges (str): a comma separated string of Ayah ranges e.g. 1:1-1:2 Example: 1:1-1:2.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1ActivityDaysEstimateReadingTimeResponse200, GetV1ActivityDaysEstimateReadingTimeResponse400, GetV1ActivityDaysEstimateReadingTimeResponse401, GetV1ActivityDaysEstimateReadingTimeResponse403, GetV1ActivityDaysEstimateReadingTimeResponse404, GetV1ActivityDaysEstimateReadingTimeResponse422, GetV1ActivityDaysEstimateReadingTimeResponse429, GetV1ActivityDaysEstimateReadingTimeResponse500, GetV1ActivityDaysEstimateReadingTimeResponse502, GetV1ActivityDaysEstimateReadingTimeResponse503, GetV1ActivityDaysEstimateReadingTimeResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            ranges=ranges,
        )
    ).parsed
