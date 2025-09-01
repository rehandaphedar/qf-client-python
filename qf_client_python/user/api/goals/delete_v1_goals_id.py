from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_v1_goals_id_category import DeleteV1GoalsIdCategory
from ...models.delete_v1_goals_id_response_200 import DeleteV1GoalsIdResponse200
from ...models.delete_v1_goals_id_response_400 import DeleteV1GoalsIdResponse400
from ...models.delete_v1_goals_id_response_401 import DeleteV1GoalsIdResponse401
from ...models.delete_v1_goals_id_response_403 import DeleteV1GoalsIdResponse403
from ...models.delete_v1_goals_id_response_404 import DeleteV1GoalsIdResponse404
from ...models.delete_v1_goals_id_response_422 import DeleteV1GoalsIdResponse422
from ...models.delete_v1_goals_id_response_429 import DeleteV1GoalsIdResponse429
from ...models.delete_v1_goals_id_response_500 import DeleteV1GoalsIdResponse500
from ...models.delete_v1_goals_id_response_502 import DeleteV1GoalsIdResponse502
from ...models.delete_v1_goals_id_response_503 import DeleteV1GoalsIdResponse503
from ...models.delete_v1_goals_id_response_504 import DeleteV1GoalsIdResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    category: DeleteV1GoalsIdCategory,
    x_timezone: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_timezone, Unset):
        headers["x-timezone"] = x_timezone

    params: dict[str, Any] = {}

    json_category = category.value
    params["category"] = json_category

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/goals/{id}".format(
            id=id,
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        DeleteV1GoalsIdResponse200,
        DeleteV1GoalsIdResponse400,
        DeleteV1GoalsIdResponse401,
        DeleteV1GoalsIdResponse403,
        DeleteV1GoalsIdResponse404,
        DeleteV1GoalsIdResponse422,
        DeleteV1GoalsIdResponse429,
        DeleteV1GoalsIdResponse500,
        DeleteV1GoalsIdResponse502,
        DeleteV1GoalsIdResponse503,
        DeleteV1GoalsIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = DeleteV1GoalsIdResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeleteV1GoalsIdResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeleteV1GoalsIdResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeleteV1GoalsIdResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeleteV1GoalsIdResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = DeleteV1GoalsIdResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = DeleteV1GoalsIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DeleteV1GoalsIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = DeleteV1GoalsIdResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = DeleteV1GoalsIdResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = DeleteV1GoalsIdResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        DeleteV1GoalsIdResponse200,
        DeleteV1GoalsIdResponse400,
        DeleteV1GoalsIdResponse401,
        DeleteV1GoalsIdResponse403,
        DeleteV1GoalsIdResponse404,
        DeleteV1GoalsIdResponse422,
        DeleteV1GoalsIdResponse429,
        DeleteV1GoalsIdResponse500,
        DeleteV1GoalsIdResponse502,
        DeleteV1GoalsIdResponse503,
        DeleteV1GoalsIdResponse504,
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
    category: DeleteV1GoalsIdCategory,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        DeleteV1GoalsIdResponse200,
        DeleteV1GoalsIdResponse400,
        DeleteV1GoalsIdResponse401,
        DeleteV1GoalsIdResponse403,
        DeleteV1GoalsIdResponse404,
        DeleteV1GoalsIdResponse422,
        DeleteV1GoalsIdResponse429,
        DeleteV1GoalsIdResponse500,
        DeleteV1GoalsIdResponse502,
        DeleteV1GoalsIdResponse503,
        DeleteV1GoalsIdResponse504,
    ]
]:
    """Delete a goal

     Delete a goal by id.

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        category (DeleteV1GoalsIdCategory): The category of the goal
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1GoalsIdResponse200, DeleteV1GoalsIdResponse400, DeleteV1GoalsIdResponse401, DeleteV1GoalsIdResponse403, DeleteV1GoalsIdResponse404, DeleteV1GoalsIdResponse422, DeleteV1GoalsIdResponse429, DeleteV1GoalsIdResponse500, DeleteV1GoalsIdResponse502, DeleteV1GoalsIdResponse503, DeleteV1GoalsIdResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        category=category,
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
    category: DeleteV1GoalsIdCategory,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        DeleteV1GoalsIdResponse200,
        DeleteV1GoalsIdResponse400,
        DeleteV1GoalsIdResponse401,
        DeleteV1GoalsIdResponse403,
        DeleteV1GoalsIdResponse404,
        DeleteV1GoalsIdResponse422,
        DeleteV1GoalsIdResponse429,
        DeleteV1GoalsIdResponse500,
        DeleteV1GoalsIdResponse502,
        DeleteV1GoalsIdResponse503,
        DeleteV1GoalsIdResponse504,
    ]
]:
    """Delete a goal

     Delete a goal by id.

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        category (DeleteV1GoalsIdCategory): The category of the goal
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1GoalsIdResponse200, DeleteV1GoalsIdResponse400, DeleteV1GoalsIdResponse401, DeleteV1GoalsIdResponse403, DeleteV1GoalsIdResponse404, DeleteV1GoalsIdResponse422, DeleteV1GoalsIdResponse429, DeleteV1GoalsIdResponse500, DeleteV1GoalsIdResponse502, DeleteV1GoalsIdResponse503, DeleteV1GoalsIdResponse504]
    """

    return sync_detailed(
        id=id,
        client=client,
        category=category,
        x_timezone=x_timezone,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    category: DeleteV1GoalsIdCategory,
    x_timezone: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        DeleteV1GoalsIdResponse200,
        DeleteV1GoalsIdResponse400,
        DeleteV1GoalsIdResponse401,
        DeleteV1GoalsIdResponse403,
        DeleteV1GoalsIdResponse404,
        DeleteV1GoalsIdResponse422,
        DeleteV1GoalsIdResponse429,
        DeleteV1GoalsIdResponse500,
        DeleteV1GoalsIdResponse502,
        DeleteV1GoalsIdResponse503,
        DeleteV1GoalsIdResponse504,
    ]
]:
    """Delete a goal

     Delete a goal by id.

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        category (DeleteV1GoalsIdCategory): The category of the goal
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[DeleteV1GoalsIdResponse200, DeleteV1GoalsIdResponse400, DeleteV1GoalsIdResponse401, DeleteV1GoalsIdResponse403, DeleteV1GoalsIdResponse404, DeleteV1GoalsIdResponse422, DeleteV1GoalsIdResponse429, DeleteV1GoalsIdResponse500, DeleteV1GoalsIdResponse502, DeleteV1GoalsIdResponse503, DeleteV1GoalsIdResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        category=category,
        x_timezone=x_timezone,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    category: DeleteV1GoalsIdCategory,
    x_timezone: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        DeleteV1GoalsIdResponse200,
        DeleteV1GoalsIdResponse400,
        DeleteV1GoalsIdResponse401,
        DeleteV1GoalsIdResponse403,
        DeleteV1GoalsIdResponse404,
        DeleteV1GoalsIdResponse422,
        DeleteV1GoalsIdResponse429,
        DeleteV1GoalsIdResponse500,
        DeleteV1GoalsIdResponse502,
        DeleteV1GoalsIdResponse503,
        DeleteV1GoalsIdResponse504,
    ]
]:
    """Delete a goal

     Delete a goal by id.

    Args:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
        category (DeleteV1GoalsIdCategory): The category of the goal
        x_timezone (Union[Unset, str]): The current timezone of the user. Not providing the value
            might affect the accuracy of how we calculate days and streaks. Example: Asia/Saigon.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[DeleteV1GoalsIdResponse200, DeleteV1GoalsIdResponse400, DeleteV1GoalsIdResponse401, DeleteV1GoalsIdResponse403, DeleteV1GoalsIdResponse404, DeleteV1GoalsIdResponse422, DeleteV1GoalsIdResponse429, DeleteV1GoalsIdResponse500, DeleteV1GoalsIdResponse502, DeleteV1GoalsIdResponse503, DeleteV1GoalsIdResponse504]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            category=category,
            x_timezone=x_timezone,
        )
    ).parsed
