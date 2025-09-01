from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_goals_body import PostV1GoalsBody
from ...models.post_v1_goals_mushaf_id import PostV1GoalsMushafId
from ...models.post_v1_goals_response_200 import PostV1GoalsResponse200
from ...models.post_v1_goals_response_400 import PostV1GoalsResponse400
from ...models.post_v1_goals_response_401 import PostV1GoalsResponse401
from ...models.post_v1_goals_response_403 import PostV1GoalsResponse403
from ...models.post_v1_goals_response_404 import PostV1GoalsResponse404
from ...models.post_v1_goals_response_422 import PostV1GoalsResponse422
from ...models.post_v1_goals_response_429 import PostV1GoalsResponse429
from ...models.post_v1_goals_response_500 import PostV1GoalsResponse500
from ...models.post_v1_goals_response_502 import PostV1GoalsResponse502
from ...models.post_v1_goals_response_503 import PostV1GoalsResponse503
from ...models.post_v1_goals_response_504 import PostV1GoalsResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostV1GoalsBody,
    mushaf_id: PostV1GoalsMushafId,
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
        "method": "post",
        "url": "/v1/goals/",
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
        PostV1GoalsResponse200,
        PostV1GoalsResponse400,
        PostV1GoalsResponse401,
        PostV1GoalsResponse403,
        PostV1GoalsResponse404,
        PostV1GoalsResponse422,
        PostV1GoalsResponse429,
        PostV1GoalsResponse500,
        PostV1GoalsResponse502,
        PostV1GoalsResponse503,
        PostV1GoalsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1GoalsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1GoalsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1GoalsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1GoalsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1GoalsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1GoalsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1GoalsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1GoalsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1GoalsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1GoalsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1GoalsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1GoalsResponse200,
        PostV1GoalsResponse400,
        PostV1GoalsResponse401,
        PostV1GoalsResponse403,
        PostV1GoalsResponse404,
        PostV1GoalsResponse422,
        PostV1GoalsResponse429,
        PostV1GoalsResponse500,
        PostV1GoalsResponse502,
        PostV1GoalsResponse503,
        PostV1GoalsResponse504,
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
    body: PostV1GoalsBody,
    mushaf_id: PostV1GoalsMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        PostV1GoalsResponse200,
        PostV1GoalsResponse400,
        PostV1GoalsResponse401,
        PostV1GoalsResponse403,
        PostV1GoalsResponse404,
        PostV1GoalsResponse422,
        PostV1GoalsResponse429,
        PostV1GoalsResponse500,
        PostV1GoalsResponse502,
        PostV1GoalsResponse503,
        PostV1GoalsResponse504,
    ]
]:
    """Create a goal

     Create a goal

    Args:
        mushaf_id (PostV1GoalsMushafId): The id of the Mushaf being used.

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
        body (PostV1GoalsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1GoalsResponse200, PostV1GoalsResponse400, PostV1GoalsResponse401, PostV1GoalsResponse403, PostV1GoalsResponse404, PostV1GoalsResponse422, PostV1GoalsResponse429, PostV1GoalsResponse500, PostV1GoalsResponse502, PostV1GoalsResponse503, PostV1GoalsResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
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
    body: PostV1GoalsBody,
    mushaf_id: PostV1GoalsMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        PostV1GoalsResponse200,
        PostV1GoalsResponse400,
        PostV1GoalsResponse401,
        PostV1GoalsResponse403,
        PostV1GoalsResponse404,
        PostV1GoalsResponse422,
        PostV1GoalsResponse429,
        PostV1GoalsResponse500,
        PostV1GoalsResponse502,
        PostV1GoalsResponse503,
        PostV1GoalsResponse504,
    ]
]:
    """Create a goal

     Create a goal

    Args:
        mushaf_id (PostV1GoalsMushafId): The id of the Mushaf being used.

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
        body (PostV1GoalsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1GoalsResponse200, PostV1GoalsResponse400, PostV1GoalsResponse401, PostV1GoalsResponse403, PostV1GoalsResponse404, PostV1GoalsResponse422, PostV1GoalsResponse429, PostV1GoalsResponse500, PostV1GoalsResponse502, PostV1GoalsResponse503, PostV1GoalsResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1GoalsBody,
    mushaf_id: PostV1GoalsMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        PostV1GoalsResponse200,
        PostV1GoalsResponse400,
        PostV1GoalsResponse401,
        PostV1GoalsResponse403,
        PostV1GoalsResponse404,
        PostV1GoalsResponse422,
        PostV1GoalsResponse429,
        PostV1GoalsResponse500,
        PostV1GoalsResponse502,
        PostV1GoalsResponse503,
        PostV1GoalsResponse504,
    ]
]:
    """Create a goal

     Create a goal

    Args:
        mushaf_id (PostV1GoalsMushafId): The id of the Mushaf being used.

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
        body (PostV1GoalsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1GoalsResponse200, PostV1GoalsResponse400, PostV1GoalsResponse401, PostV1GoalsResponse403, PostV1GoalsResponse404, PostV1GoalsResponse422, PostV1GoalsResponse429, PostV1GoalsResponse500, PostV1GoalsResponse502, PostV1GoalsResponse503, PostV1GoalsResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
        mushaf_id=mushaf_id,
        x_timezone=x_timezone,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1GoalsBody,
    mushaf_id: PostV1GoalsMushafId,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        PostV1GoalsResponse200,
        PostV1GoalsResponse400,
        PostV1GoalsResponse401,
        PostV1GoalsResponse403,
        PostV1GoalsResponse404,
        PostV1GoalsResponse422,
        PostV1GoalsResponse429,
        PostV1GoalsResponse500,
        PostV1GoalsResponse502,
        PostV1GoalsResponse503,
        PostV1GoalsResponse504,
    ]
]:
    """Create a goal

     Create a goal

    Args:
        mushaf_id (PostV1GoalsMushafId): The id of the Mushaf being used.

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
        body (PostV1GoalsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1GoalsResponse200, PostV1GoalsResponse400, PostV1GoalsResponse401, PostV1GoalsResponse403, PostV1GoalsResponse404, PostV1GoalsResponse422, PostV1GoalsResponse429, PostV1GoalsResponse500, PostV1GoalsResponse502, PostV1GoalsResponse503, PostV1GoalsResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            mushaf_id=mushaf_id,
            x_timezone=x_timezone,
        )
    ).parsed
