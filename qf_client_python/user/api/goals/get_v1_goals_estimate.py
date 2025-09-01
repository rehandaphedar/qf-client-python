from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_goals_estimate_mushaf_id import GetV1GoalsEstimateMushafId
from ...models.get_v1_goals_estimate_response_200 import GetV1GoalsEstimateResponse200
from ...models.get_v1_goals_estimate_response_400 import GetV1GoalsEstimateResponse400
from ...models.get_v1_goals_estimate_response_401 import GetV1GoalsEstimateResponse401
from ...models.get_v1_goals_estimate_response_403 import GetV1GoalsEstimateResponse403
from ...models.get_v1_goals_estimate_response_404 import GetV1GoalsEstimateResponse404
from ...models.get_v1_goals_estimate_response_422 import GetV1GoalsEstimateResponse422
from ...models.get_v1_goals_estimate_response_429 import GetV1GoalsEstimateResponse429
from ...models.get_v1_goals_estimate_response_500 import GetV1GoalsEstimateResponse500
from ...models.get_v1_goals_estimate_response_502 import GetV1GoalsEstimateResponse502
from ...models.get_v1_goals_estimate_response_503 import GetV1GoalsEstimateResponse503
from ...models.get_v1_goals_estimate_response_504 import GetV1GoalsEstimateResponse504
from ...models.get_v1_goals_estimate_type import GetV1GoalsEstimateType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    type_: GetV1GoalsEstimateType,
    amount: Union[int, str],
    duration: Union[Unset, int] = UNSET,
    mushaf_id: GetV1GoalsEstimateMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_timezone, Unset):
        headers["x-timezone"] = x_timezone

    params: dict[str, Any] = {}

    json_type_ = type_.value
    params["type"] = json_type_

    json_amount: Union[int, str]
    json_amount = amount
    params["amount"] = json_amount

    params["duration"] = duration

    json_mushaf_id = mushaf_id.value
    params["mushafId"] = json_mushaf_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/goals/estimate",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1GoalsEstimateResponse200,
        GetV1GoalsEstimateResponse400,
        GetV1GoalsEstimateResponse401,
        GetV1GoalsEstimateResponse403,
        GetV1GoalsEstimateResponse404,
        GetV1GoalsEstimateResponse422,
        GetV1GoalsEstimateResponse429,
        GetV1GoalsEstimateResponse500,
        GetV1GoalsEstimateResponse502,
        GetV1GoalsEstimateResponse503,
        GetV1GoalsEstimateResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1GoalsEstimateResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1GoalsEstimateResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1GoalsEstimateResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1GoalsEstimateResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1GoalsEstimateResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1GoalsEstimateResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1GoalsEstimateResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1GoalsEstimateResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1GoalsEstimateResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1GoalsEstimateResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1GoalsEstimateResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1GoalsEstimateResponse200,
        GetV1GoalsEstimateResponse400,
        GetV1GoalsEstimateResponse401,
        GetV1GoalsEstimateResponse403,
        GetV1GoalsEstimateResponse404,
        GetV1GoalsEstimateResponse422,
        GetV1GoalsEstimateResponse429,
        GetV1GoalsEstimateResponse500,
        GetV1GoalsEstimateResponse502,
        GetV1GoalsEstimateResponse503,
        GetV1GoalsEstimateResponse504,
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
    type_: GetV1GoalsEstimateType,
    amount: Union[int, str],
    duration: Union[Unset, int] = UNSET,
    mushaf_id: GetV1GoalsEstimateMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1GoalsEstimateResponse200,
        GetV1GoalsEstimateResponse400,
        GetV1GoalsEstimateResponse401,
        GetV1GoalsEstimateResponse403,
        GetV1GoalsEstimateResponse404,
        GetV1GoalsEstimateResponse422,
        GetV1GoalsEstimateResponse429,
        GetV1GoalsEstimateResponse500,
        GetV1GoalsEstimateResponse502,
        GetV1GoalsEstimateResponse503,
        GetV1GoalsEstimateResponse504,
    ]
]:
    """Generate timeline estimation

     Generate a timeline up to a week of the minimum daily amount required to meet the goal.

    Args:
        type_ (GetV1GoalsEstimateType): The type of the goal. Example: QURAN_TIME.
        amount (Union[int, str]): The amount of the goal. Depending on the goal type, the amount
            value and format will be different
        duration (Union[Unset, int]): The duration of the goal in days. If it's empty it means the
            goal is a daily goal and not duration-based.
        mushaf_id (GetV1GoalsEstimateMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1GoalsEstimateResponse200, GetV1GoalsEstimateResponse400, GetV1GoalsEstimateResponse401, GetV1GoalsEstimateResponse403, GetV1GoalsEstimateResponse404, GetV1GoalsEstimateResponse422, GetV1GoalsEstimateResponse429, GetV1GoalsEstimateResponse500, GetV1GoalsEstimateResponse502, GetV1GoalsEstimateResponse503, GetV1GoalsEstimateResponse504]]
    """

    kwargs = _get_kwargs(
        type_=type_,
        amount=amount,
        duration=duration,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    type_: GetV1GoalsEstimateType,
    amount: Union[int, str],
    duration: Union[Unset, int] = UNSET,
    mushaf_id: GetV1GoalsEstimateMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1GoalsEstimateResponse200,
        GetV1GoalsEstimateResponse400,
        GetV1GoalsEstimateResponse401,
        GetV1GoalsEstimateResponse403,
        GetV1GoalsEstimateResponse404,
        GetV1GoalsEstimateResponse422,
        GetV1GoalsEstimateResponse429,
        GetV1GoalsEstimateResponse500,
        GetV1GoalsEstimateResponse502,
        GetV1GoalsEstimateResponse503,
        GetV1GoalsEstimateResponse504,
    ]
]:
    """Generate timeline estimation

     Generate a timeline up to a week of the minimum daily amount required to meet the goal.

    Args:
        type_ (GetV1GoalsEstimateType): The type of the goal. Example: QURAN_TIME.
        amount (Union[int, str]): The amount of the goal. Depending on the goal type, the amount
            value and format will be different
        duration (Union[Unset, int]): The duration of the goal in days. If it's empty it means the
            goal is a daily goal and not duration-based.
        mushaf_id (GetV1GoalsEstimateMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1GoalsEstimateResponse200, GetV1GoalsEstimateResponse400, GetV1GoalsEstimateResponse401, GetV1GoalsEstimateResponse403, GetV1GoalsEstimateResponse404, GetV1GoalsEstimateResponse422, GetV1GoalsEstimateResponse429, GetV1GoalsEstimateResponse500, GetV1GoalsEstimateResponse502, GetV1GoalsEstimateResponse503, GetV1GoalsEstimateResponse504]
    """

    return sync_detailed(
        client=client,
        type_=type_,
        amount=amount,
        duration=duration,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    type_: GetV1GoalsEstimateType,
    amount: Union[int, str],
    duration: Union[Unset, int] = UNSET,
    mushaf_id: GetV1GoalsEstimateMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1GoalsEstimateResponse200,
        GetV1GoalsEstimateResponse400,
        GetV1GoalsEstimateResponse401,
        GetV1GoalsEstimateResponse403,
        GetV1GoalsEstimateResponse404,
        GetV1GoalsEstimateResponse422,
        GetV1GoalsEstimateResponse429,
        GetV1GoalsEstimateResponse500,
        GetV1GoalsEstimateResponse502,
        GetV1GoalsEstimateResponse503,
        GetV1GoalsEstimateResponse504,
    ]
]:
    """Generate timeline estimation

     Generate a timeline up to a week of the minimum daily amount required to meet the goal.

    Args:
        type_ (GetV1GoalsEstimateType): The type of the goal. Example: QURAN_TIME.
        amount (Union[int, str]): The amount of the goal. Depending on the goal type, the amount
            value and format will be different
        duration (Union[Unset, int]): The duration of the goal in days. If it's empty it means the
            goal is a daily goal and not duration-based.
        mushaf_id (GetV1GoalsEstimateMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1GoalsEstimateResponse200, GetV1GoalsEstimateResponse400, GetV1GoalsEstimateResponse401, GetV1GoalsEstimateResponse403, GetV1GoalsEstimateResponse404, GetV1GoalsEstimateResponse422, GetV1GoalsEstimateResponse429, GetV1GoalsEstimateResponse500, GetV1GoalsEstimateResponse502, GetV1GoalsEstimateResponse503, GetV1GoalsEstimateResponse504]]
    """

    kwargs = _get_kwargs(
        type_=type_,
        amount=amount,
        duration=duration,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    type_: GetV1GoalsEstimateType,
    amount: Union[int, str],
    duration: Union[Unset, int] = UNSET,
    mushaf_id: GetV1GoalsEstimateMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1GoalsEstimateResponse200,
        GetV1GoalsEstimateResponse400,
        GetV1GoalsEstimateResponse401,
        GetV1GoalsEstimateResponse403,
        GetV1GoalsEstimateResponse404,
        GetV1GoalsEstimateResponse422,
        GetV1GoalsEstimateResponse429,
        GetV1GoalsEstimateResponse500,
        GetV1GoalsEstimateResponse502,
        GetV1GoalsEstimateResponse503,
        GetV1GoalsEstimateResponse504,
    ]
]:
    """Generate timeline estimation

     Generate a timeline up to a week of the minimum daily amount required to meet the goal.

    Args:
        type_ (GetV1GoalsEstimateType): The type of the goal. Example: QURAN_TIME.
        amount (Union[int, str]): The amount of the goal. Depending on the goal type, the amount
            value and format will be different
        duration (Union[Unset, int]): The duration of the goal in days. If it's empty it means the
            goal is a daily goal and not duration-based.
        mushaf_id (GetV1GoalsEstimateMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1GoalsEstimateResponse200, GetV1GoalsEstimateResponse400, GetV1GoalsEstimateResponse401, GetV1GoalsEstimateResponse403, GetV1GoalsEstimateResponse404, GetV1GoalsEstimateResponse422, GetV1GoalsEstimateResponse429, GetV1GoalsEstimateResponse500, GetV1GoalsEstimateResponse502, GetV1GoalsEstimateResponse503, GetV1GoalsEstimateResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            type_=type_,
            amount=amount,
            duration=duration,
            mushaf_id=mushaf_id,
            x_timezone=x_timezone,
        )
    ).parsed
