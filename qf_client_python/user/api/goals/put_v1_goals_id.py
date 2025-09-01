from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.put_v1_goals_id_body import PutV1GoalsIdBody
from ...models.put_v1_goals_id_mushaf_id import PutV1GoalsIdMushafId
from ...models.put_v1_goals_id_response_200 import PutV1GoalsIdResponse200
from ...models.put_v1_goals_id_response_400 import PutV1GoalsIdResponse400
from ...models.put_v1_goals_id_response_401 import PutV1GoalsIdResponse401
from ...models.put_v1_goals_id_response_403 import PutV1GoalsIdResponse403
from ...models.put_v1_goals_id_response_404 import PutV1GoalsIdResponse404
from ...models.put_v1_goals_id_response_422 import PutV1GoalsIdResponse422
from ...models.put_v1_goals_id_response_429 import PutV1GoalsIdResponse429
from ...models.put_v1_goals_id_response_500 import PutV1GoalsIdResponse500
from ...models.put_v1_goals_id_response_502 import PutV1GoalsIdResponse502
from ...models.put_v1_goals_id_response_503 import PutV1GoalsIdResponse503
from ...models.put_v1_goals_id_response_504 import PutV1GoalsIdResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: PutV1GoalsIdBody,
    mushaf_id: PutV1GoalsIdMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_timezone, Unset):
        headers["x-timezone"] = x_timezone

    params: dict[str, Any] = {}

    json_mushaf_id = mushaf_id.value
    params["mushafId"] = json_mushaf_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/goals/{id}".format(
            id=id,
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PutV1GoalsIdResponse200,
        PutV1GoalsIdResponse400,
        PutV1GoalsIdResponse401,
        PutV1GoalsIdResponse403,
        PutV1GoalsIdResponse404,
        PutV1GoalsIdResponse422,
        PutV1GoalsIdResponse429,
        PutV1GoalsIdResponse500,
        PutV1GoalsIdResponse502,
        PutV1GoalsIdResponse503,
        PutV1GoalsIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PutV1GoalsIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PutV1GoalsIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PutV1GoalsIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PutV1GoalsIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PutV1GoalsIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PutV1GoalsIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PutV1GoalsIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PutV1GoalsIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PutV1GoalsIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PutV1GoalsIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PutV1GoalsIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PutV1GoalsIdResponse200,
        PutV1GoalsIdResponse400,
        PutV1GoalsIdResponse401,
        PutV1GoalsIdResponse403,
        PutV1GoalsIdResponse404,
        PutV1GoalsIdResponse422,
        PutV1GoalsIdResponse429,
        PutV1GoalsIdResponse500,
        PutV1GoalsIdResponse502,
        PutV1GoalsIdResponse503,
        PutV1GoalsIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GoalsIdBody,
    mushaf_id: PutV1GoalsIdMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        PutV1GoalsIdResponse200,
        PutV1GoalsIdResponse400,
        PutV1GoalsIdResponse401,
        PutV1GoalsIdResponse403,
        PutV1GoalsIdResponse404,
        PutV1GoalsIdResponse422,
        PutV1GoalsIdResponse429,
        PutV1GoalsIdResponse500,
        PutV1GoalsIdResponse502,
        PutV1GoalsIdResponse503,
        PutV1GoalsIdResponse504,
    ]
]:
    """Update a goal

     Update a goal

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        mushaf_id (PutV1GoalsIdMushafId): The id of the Mushaf being used.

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
        body (PutV1GoalsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1GoalsIdResponse200, PutV1GoalsIdResponse400, PutV1GoalsIdResponse401, PutV1GoalsIdResponse403, PutV1GoalsIdResponse404, PutV1GoalsIdResponse422, PutV1GoalsIdResponse429, PutV1GoalsIdResponse500, PutV1GoalsIdResponse502, PutV1GoalsIdResponse503, PutV1GoalsIdResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GoalsIdBody,
    mushaf_id: PutV1GoalsIdMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        PutV1GoalsIdResponse200,
        PutV1GoalsIdResponse400,
        PutV1GoalsIdResponse401,
        PutV1GoalsIdResponse403,
        PutV1GoalsIdResponse404,
        PutV1GoalsIdResponse422,
        PutV1GoalsIdResponse429,
        PutV1GoalsIdResponse500,
        PutV1GoalsIdResponse502,
        PutV1GoalsIdResponse503,
        PutV1GoalsIdResponse504,
    ]
]:
    """Update a goal

     Update a goal

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        mushaf_id (PutV1GoalsIdMushafId): The id of the Mushaf being used.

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
        body (PutV1GoalsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1GoalsIdResponse200, PutV1GoalsIdResponse400, PutV1GoalsIdResponse401, PutV1GoalsIdResponse403, PutV1GoalsIdResponse404, PutV1GoalsIdResponse422, PutV1GoalsIdResponse429, PutV1GoalsIdResponse500, PutV1GoalsIdResponse502, PutV1GoalsIdResponse503, PutV1GoalsIdResponse504]
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GoalsIdBody,
    mushaf_id: PutV1GoalsIdMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        PutV1GoalsIdResponse200,
        PutV1GoalsIdResponse400,
        PutV1GoalsIdResponse401,
        PutV1GoalsIdResponse403,
        PutV1GoalsIdResponse404,
        PutV1GoalsIdResponse422,
        PutV1GoalsIdResponse429,
        PutV1GoalsIdResponse500,
        PutV1GoalsIdResponse502,
        PutV1GoalsIdResponse503,
        PutV1GoalsIdResponse504,
    ]
]:
    """Update a goal

     Update a goal

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        mushaf_id (PutV1GoalsIdMushafId): The id of the Mushaf being used.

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
        body (PutV1GoalsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1GoalsIdResponse200, PutV1GoalsIdResponse400, PutV1GoalsIdResponse401, PutV1GoalsIdResponse403, PutV1GoalsIdResponse404, PutV1GoalsIdResponse422, PutV1GoalsIdResponse429, PutV1GoalsIdResponse500, PutV1GoalsIdResponse502, PutV1GoalsIdResponse503, PutV1GoalsIdResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GoalsIdBody,
    mushaf_id: PutV1GoalsIdMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        PutV1GoalsIdResponse200,
        PutV1GoalsIdResponse400,
        PutV1GoalsIdResponse401,
        PutV1GoalsIdResponse403,
        PutV1GoalsIdResponse404,
        PutV1GoalsIdResponse422,
        PutV1GoalsIdResponse429,
        PutV1GoalsIdResponse500,
        PutV1GoalsIdResponse502,
        PutV1GoalsIdResponse503,
        PutV1GoalsIdResponse504,
    ]
]:
    """Update a goal

     Update a goal

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        mushaf_id (PutV1GoalsIdMushafId): The id of the Mushaf being used.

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
        body (PutV1GoalsIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1GoalsIdResponse200, PutV1GoalsIdResponse400, PutV1GoalsIdResponse401, PutV1GoalsIdResponse403, PutV1GoalsIdResponse404, PutV1GoalsIdResponse422, PutV1GoalsIdResponse429, PutV1GoalsIdResponse500, PutV1GoalsIdResponse502, PutV1GoalsIdResponse503, PutV1GoalsIdResponse504]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            mushaf_id=mushaf_id,
            x_timezone=x_timezone,
        )
    ).parsed
