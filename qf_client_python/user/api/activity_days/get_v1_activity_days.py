from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_activity_days_date_order_by import GetV1ActivityDaysDateOrderBy
from ...models.get_v1_activity_days_response_200 import GetV1ActivityDaysResponse200
from ...models.get_v1_activity_days_response_400 import GetV1ActivityDaysResponse400
from ...models.get_v1_activity_days_response_401 import GetV1ActivityDaysResponse401
from ...models.get_v1_activity_days_response_403 import GetV1ActivityDaysResponse403
from ...models.get_v1_activity_days_response_404 import GetV1ActivityDaysResponse404
from ...models.get_v1_activity_days_response_422 import GetV1ActivityDaysResponse422
from ...models.get_v1_activity_days_response_429 import GetV1ActivityDaysResponse429
from ...models.get_v1_activity_days_response_500 import GetV1ActivityDaysResponse500
from ...models.get_v1_activity_days_response_502 import GetV1ActivityDaysResponse502
from ...models.get_v1_activity_days_response_503 import GetV1ActivityDaysResponse503
from ...models.get_v1_activity_days_response_504 import GetV1ActivityDaysResponse504
from ...models.get_v1_activity_days_type import GetV1ActivityDaysType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: Union[Unset, str] = UNSET,
    to: Union[Unset, str] = UNSET,
    date_order_by: Union[
        Unset, GetV1ActivityDaysDateOrderBy
    ] = GetV1ActivityDaysDateOrderBy.DESC,
    type_: Union[Unset, GetV1ActivityDaysType] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    json_date_order_by: Union[Unset, str] = UNSET
    if not isinstance(date_order_by, Unset):
        json_date_order_by = date_order_by.value

    params["dateOrderBy"] = json_date_order_by

    json_type_: Union[Unset, str] = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["last"] = last

    json_first: Union[Unset, int]
    if isinstance(first, Unset):
        json_first = UNSET
    else:
        json_first = first
    params["first"] = json_first

    json_after: Union[Unset, str]
    if isinstance(after, Unset):
        json_after = UNSET
    else:
        json_after = after
    params["after"] = json_after

    json_before: Union[Unset, str]
    if isinstance(before, Unset):
        json_before = UNSET
    else:
        json_before = before
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/activity-days/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1ActivityDaysResponse200,
        GetV1ActivityDaysResponse400,
        GetV1ActivityDaysResponse401,
        GetV1ActivityDaysResponse403,
        GetV1ActivityDaysResponse404,
        GetV1ActivityDaysResponse422,
        GetV1ActivityDaysResponse429,
        GetV1ActivityDaysResponse500,
        GetV1ActivityDaysResponse502,
        GetV1ActivityDaysResponse503,
        GetV1ActivityDaysResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1ActivityDaysResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1ActivityDaysResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1ActivityDaysResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1ActivityDaysResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1ActivityDaysResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1ActivityDaysResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1ActivityDaysResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1ActivityDaysResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1ActivityDaysResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1ActivityDaysResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1ActivityDaysResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1ActivityDaysResponse200,
        GetV1ActivityDaysResponse400,
        GetV1ActivityDaysResponse401,
        GetV1ActivityDaysResponse403,
        GetV1ActivityDaysResponse404,
        GetV1ActivityDaysResponse422,
        GetV1ActivityDaysResponse429,
        GetV1ActivityDaysResponse500,
        GetV1ActivityDaysResponse502,
        GetV1ActivityDaysResponse503,
        GetV1ActivityDaysResponse504,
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
    from_: Union[Unset, str] = UNSET,
    to: Union[Unset, str] = UNSET,
    date_order_by: Union[
        Unset, GetV1ActivityDaysDateOrderBy
    ] = GetV1ActivityDaysDateOrderBy.DESC,
    type_: Union[Unset, GetV1ActivityDaysType] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1ActivityDaysResponse200,
        GetV1ActivityDaysResponse400,
        GetV1ActivityDaysResponse401,
        GetV1ActivityDaysResponse403,
        GetV1ActivityDaysResponse404,
        GetV1ActivityDaysResponse422,
        GetV1ActivityDaysResponse429,
        GetV1ActivityDaysResponse500,
        GetV1ActivityDaysResponse502,
        GetV1ActivityDaysResponse503,
        GetV1ActivityDaysResponse504,
    ]
]:
    """Get activity days

     Get user activity days.

    Args:
        from_ (Union[Unset, str]): The start date of the activity days Example: 2023-09-01.
        to (Union[Unset, str]): The last date of the activity days Example: 2023-09-31.
        date_order_by (Union[Unset, GetV1ActivityDaysDateOrderBy]): Order by activity day's date
            Default: GetV1ActivityDaysDateOrderBy.DESC. Example: desc.
        type_ (Union[Unset, GetV1ActivityDaysType]): The type of the activity day Example: QURAN.
        last (Union[Unset, int]): The number of items to be fetched. Should be used together with
            `before` Example: 10.
        first (Union[Unset, int]): The number of items to be fetched. Example: 10.
        after (Union[Unset, str]): The cursor after which you want to get the next page of items.
            Should be used together with `first` Example: cmeswvdwi0000d2943c444xrw.
        before (Union[Unset, str]): The cursor before which the previous page of items will be
            fetched. Should be used together with `last` Example: cmeswvdwj0001d294emyig7ux.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1ActivityDaysResponse200, GetV1ActivityDaysResponse400, GetV1ActivityDaysResponse401, GetV1ActivityDaysResponse403, GetV1ActivityDaysResponse404, GetV1ActivityDaysResponse422, GetV1ActivityDaysResponse429, GetV1ActivityDaysResponse500, GetV1ActivityDaysResponse502, GetV1ActivityDaysResponse503, GetV1ActivityDaysResponse504]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        date_order_by=date_order_by,
        type_=type_,
        last=last,
        first=first,
        after=after,
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, str] = UNSET,
    to: Union[Unset, str] = UNSET,
    date_order_by: Union[
        Unset, GetV1ActivityDaysDateOrderBy
    ] = GetV1ActivityDaysDateOrderBy.DESC,
    type_: Union[Unset, GetV1ActivityDaysType] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1ActivityDaysResponse200,
        GetV1ActivityDaysResponse400,
        GetV1ActivityDaysResponse401,
        GetV1ActivityDaysResponse403,
        GetV1ActivityDaysResponse404,
        GetV1ActivityDaysResponse422,
        GetV1ActivityDaysResponse429,
        GetV1ActivityDaysResponse500,
        GetV1ActivityDaysResponse502,
        GetV1ActivityDaysResponse503,
        GetV1ActivityDaysResponse504,
    ]
]:
    """Get activity days

     Get user activity days.

    Args:
        from_ (Union[Unset, str]): The start date of the activity days Example: 2023-09-01.
        to (Union[Unset, str]): The last date of the activity days Example: 2023-09-31.
        date_order_by (Union[Unset, GetV1ActivityDaysDateOrderBy]): Order by activity day's date
            Default: GetV1ActivityDaysDateOrderBy.DESC. Example: desc.
        type_ (Union[Unset, GetV1ActivityDaysType]): The type of the activity day Example: QURAN.
        last (Union[Unset, int]): The number of items to be fetched. Should be used together with
            `before` Example: 10.
        first (Union[Unset, int]): The number of items to be fetched. Example: 10.
        after (Union[Unset, str]): The cursor after which you want to get the next page of items.
            Should be used together with `first` Example: cmeswvdwi0000d2943c444xrw.
        before (Union[Unset, str]): The cursor before which the previous page of items will be
            fetched. Should be used together with `last` Example: cmeswvdwj0001d294emyig7ux.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1ActivityDaysResponse200, GetV1ActivityDaysResponse400, GetV1ActivityDaysResponse401, GetV1ActivityDaysResponse403, GetV1ActivityDaysResponse404, GetV1ActivityDaysResponse422, GetV1ActivityDaysResponse429, GetV1ActivityDaysResponse500, GetV1ActivityDaysResponse502, GetV1ActivityDaysResponse503, GetV1ActivityDaysResponse504]
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        date_order_by=date_order_by,
        type_=type_,
        last=last,
        first=first,
        after=after,
        before=before,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, str] = UNSET,
    to: Union[Unset, str] = UNSET,
    date_order_by: Union[
        Unset, GetV1ActivityDaysDateOrderBy
    ] = GetV1ActivityDaysDateOrderBy.DESC,
    type_: Union[Unset, GetV1ActivityDaysType] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1ActivityDaysResponse200,
        GetV1ActivityDaysResponse400,
        GetV1ActivityDaysResponse401,
        GetV1ActivityDaysResponse403,
        GetV1ActivityDaysResponse404,
        GetV1ActivityDaysResponse422,
        GetV1ActivityDaysResponse429,
        GetV1ActivityDaysResponse500,
        GetV1ActivityDaysResponse502,
        GetV1ActivityDaysResponse503,
        GetV1ActivityDaysResponse504,
    ]
]:
    """Get activity days

     Get user activity days.

    Args:
        from_ (Union[Unset, str]): The start date of the activity days Example: 2023-09-01.
        to (Union[Unset, str]): The last date of the activity days Example: 2023-09-31.
        date_order_by (Union[Unset, GetV1ActivityDaysDateOrderBy]): Order by activity day's date
            Default: GetV1ActivityDaysDateOrderBy.DESC. Example: desc.
        type_ (Union[Unset, GetV1ActivityDaysType]): The type of the activity day Example: QURAN.
        last (Union[Unset, int]): The number of items to be fetched. Should be used together with
            `before` Example: 10.
        first (Union[Unset, int]): The number of items to be fetched. Example: 10.
        after (Union[Unset, str]): The cursor after which you want to get the next page of items.
            Should be used together with `first` Example: cmeswvdwi0000d2943c444xrw.
        before (Union[Unset, str]): The cursor before which the previous page of items will be
            fetched. Should be used together with `last` Example: cmeswvdwj0001d294emyig7ux.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1ActivityDaysResponse200, GetV1ActivityDaysResponse400, GetV1ActivityDaysResponse401, GetV1ActivityDaysResponse403, GetV1ActivityDaysResponse404, GetV1ActivityDaysResponse422, GetV1ActivityDaysResponse429, GetV1ActivityDaysResponse500, GetV1ActivityDaysResponse502, GetV1ActivityDaysResponse503, GetV1ActivityDaysResponse504]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        date_order_by=date_order_by,
        type_=type_,
        last=last,
        first=first,
        after=after,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: Union[Unset, str] = UNSET,
    to: Union[Unset, str] = UNSET,
    date_order_by: Union[
        Unset, GetV1ActivityDaysDateOrderBy
    ] = GetV1ActivityDaysDateOrderBy.DESC,
    type_: Union[Unset, GetV1ActivityDaysType] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1ActivityDaysResponse200,
        GetV1ActivityDaysResponse400,
        GetV1ActivityDaysResponse401,
        GetV1ActivityDaysResponse403,
        GetV1ActivityDaysResponse404,
        GetV1ActivityDaysResponse422,
        GetV1ActivityDaysResponse429,
        GetV1ActivityDaysResponse500,
        GetV1ActivityDaysResponse502,
        GetV1ActivityDaysResponse503,
        GetV1ActivityDaysResponse504,
    ]
]:
    """Get activity days

     Get user activity days.

    Args:
        from_ (Union[Unset, str]): The start date of the activity days Example: 2023-09-01.
        to (Union[Unset, str]): The last date of the activity days Example: 2023-09-31.
        date_order_by (Union[Unset, GetV1ActivityDaysDateOrderBy]): Order by activity day's date
            Default: GetV1ActivityDaysDateOrderBy.DESC. Example: desc.
        type_ (Union[Unset, GetV1ActivityDaysType]): The type of the activity day Example: QURAN.
        last (Union[Unset, int]): The number of items to be fetched. Should be used together with
            `before` Example: 10.
        first (Union[Unset, int]): The number of items to be fetched. Example: 10.
        after (Union[Unset, str]): The cursor after which you want to get the next page of items.
            Should be used together with `first` Example: cmeswvdwi0000d2943c444xrw.
        before (Union[Unset, str]): The cursor before which the previous page of items will be
            fetched. Should be used together with `last` Example: cmeswvdwj0001d294emyig7ux.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1ActivityDaysResponse200, GetV1ActivityDaysResponse400, GetV1ActivityDaysResponse401, GetV1ActivityDaysResponse403, GetV1ActivityDaysResponse404, GetV1ActivityDaysResponse422, GetV1ActivityDaysResponse429, GetV1ActivityDaysResponse500, GetV1ActivityDaysResponse502, GetV1ActivityDaysResponse503, GetV1ActivityDaysResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            date_order_by=date_order_by,
            type_=type_,
            last=last,
            first=first,
            after=after,
            before=before,
        )
    ).parsed
