from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_collections_collection_id_response_200 import (
    GetV1CollectionsCollectionIdResponse200,
)
from ...models.get_v1_collections_collection_id_response_400 import (
    GetV1CollectionsCollectionIdResponse400,
)
from ...models.get_v1_collections_collection_id_response_401 import (
    GetV1CollectionsCollectionIdResponse401,
)
from ...models.get_v1_collections_collection_id_response_403 import (
    GetV1CollectionsCollectionIdResponse403,
)
from ...models.get_v1_collections_collection_id_response_404 import (
    GetV1CollectionsCollectionIdResponse404,
)
from ...models.get_v1_collections_collection_id_response_422 import (
    GetV1CollectionsCollectionIdResponse422,
)
from ...models.get_v1_collections_collection_id_response_429 import (
    GetV1CollectionsCollectionIdResponse429,
)
from ...models.get_v1_collections_collection_id_response_500 import (
    GetV1CollectionsCollectionIdResponse500,
)
from ...models.get_v1_collections_collection_id_response_502 import (
    GetV1CollectionsCollectionIdResponse502,
)
from ...models.get_v1_collections_collection_id_response_503 import (
    GetV1CollectionsCollectionIdResponse503,
)
from ...models.get_v1_collections_collection_id_response_504 import (
    GetV1CollectionsCollectionIdResponse504,
)
from ...models.get_v1_collections_collection_id_sort_by import (
    GetV1CollectionsCollectionIdSortBy,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    collection_id: str,
    *,
    sort_by: Union[Unset, GetV1CollectionsCollectionIdSortBy] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_sort_by: Union[Unset, str] = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sortBy"] = json_sort_by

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
        "url": "/v1/collections/{collection_id}".format(
            collection_id=collection_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1CollectionsCollectionIdResponse200,
        GetV1CollectionsCollectionIdResponse400,
        GetV1CollectionsCollectionIdResponse401,
        GetV1CollectionsCollectionIdResponse403,
        GetV1CollectionsCollectionIdResponse404,
        GetV1CollectionsCollectionIdResponse422,
        GetV1CollectionsCollectionIdResponse429,
        GetV1CollectionsCollectionIdResponse500,
        GetV1CollectionsCollectionIdResponse502,
        GetV1CollectionsCollectionIdResponse503,
        GetV1CollectionsCollectionIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1CollectionsCollectionIdResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = GetV1CollectionsCollectionIdResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = GetV1CollectionsCollectionIdResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = GetV1CollectionsCollectionIdResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = GetV1CollectionsCollectionIdResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = GetV1CollectionsCollectionIdResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = GetV1CollectionsCollectionIdResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = GetV1CollectionsCollectionIdResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = GetV1CollectionsCollectionIdResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = GetV1CollectionsCollectionIdResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = GetV1CollectionsCollectionIdResponse504.from_dict(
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
        GetV1CollectionsCollectionIdResponse200,
        GetV1CollectionsCollectionIdResponse400,
        GetV1CollectionsCollectionIdResponse401,
        GetV1CollectionsCollectionIdResponse403,
        GetV1CollectionsCollectionIdResponse404,
        GetV1CollectionsCollectionIdResponse422,
        GetV1CollectionsCollectionIdResponse429,
        GetV1CollectionsCollectionIdResponse500,
        GetV1CollectionsCollectionIdResponse502,
        GetV1CollectionsCollectionIdResponse503,
        GetV1CollectionsCollectionIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    sort_by: Union[Unset, GetV1CollectionsCollectionIdSortBy] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1CollectionsCollectionIdResponse200,
        GetV1CollectionsCollectionIdResponse400,
        GetV1CollectionsCollectionIdResponse401,
        GetV1CollectionsCollectionIdResponse403,
        GetV1CollectionsCollectionIdResponse404,
        GetV1CollectionsCollectionIdResponse422,
        GetV1CollectionsCollectionIdResponse429,
        GetV1CollectionsCollectionIdResponse500,
        GetV1CollectionsCollectionIdResponse502,
        GetV1CollectionsCollectionIdResponse503,
        GetV1CollectionsCollectionIdResponse504,
    ]
]:
    """Get collection items by id

     Get all resources that belong to an existing collection by collection id.

    Args:
        collection_id (str):  Example: cmeswvejx000cd2940jxl90rm.
        sort_by (Union[Unset, GetV1CollectionsCollectionIdSortBy]): Sort the collection items
            either by the time they were added at descendingly or by Ayah key.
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
        Response[Union[GetV1CollectionsCollectionIdResponse200, GetV1CollectionsCollectionIdResponse400, GetV1CollectionsCollectionIdResponse401, GetV1CollectionsCollectionIdResponse403, GetV1CollectionsCollectionIdResponse404, GetV1CollectionsCollectionIdResponse422, GetV1CollectionsCollectionIdResponse429, GetV1CollectionsCollectionIdResponse500, GetV1CollectionsCollectionIdResponse502, GetV1CollectionsCollectionIdResponse503, GetV1CollectionsCollectionIdResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        sort_by=sort_by,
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
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    sort_by: Union[Unset, GetV1CollectionsCollectionIdSortBy] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1CollectionsCollectionIdResponse200,
        GetV1CollectionsCollectionIdResponse400,
        GetV1CollectionsCollectionIdResponse401,
        GetV1CollectionsCollectionIdResponse403,
        GetV1CollectionsCollectionIdResponse404,
        GetV1CollectionsCollectionIdResponse422,
        GetV1CollectionsCollectionIdResponse429,
        GetV1CollectionsCollectionIdResponse500,
        GetV1CollectionsCollectionIdResponse502,
        GetV1CollectionsCollectionIdResponse503,
        GetV1CollectionsCollectionIdResponse504,
    ]
]:
    """Get collection items by id

     Get all resources that belong to an existing collection by collection id.

    Args:
        collection_id (str):  Example: cmeswvejx000cd2940jxl90rm.
        sort_by (Union[Unset, GetV1CollectionsCollectionIdSortBy]): Sort the collection items
            either by the time they were added at descendingly or by Ayah key.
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
        Union[GetV1CollectionsCollectionIdResponse200, GetV1CollectionsCollectionIdResponse400, GetV1CollectionsCollectionIdResponse401, GetV1CollectionsCollectionIdResponse403, GetV1CollectionsCollectionIdResponse404, GetV1CollectionsCollectionIdResponse422, GetV1CollectionsCollectionIdResponse429, GetV1CollectionsCollectionIdResponse500, GetV1CollectionsCollectionIdResponse502, GetV1CollectionsCollectionIdResponse503, GetV1CollectionsCollectionIdResponse504]
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        sort_by=sort_by,
        last=last,
        first=first,
        after=after,
        before=before,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    sort_by: Union[Unset, GetV1CollectionsCollectionIdSortBy] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1CollectionsCollectionIdResponse200,
        GetV1CollectionsCollectionIdResponse400,
        GetV1CollectionsCollectionIdResponse401,
        GetV1CollectionsCollectionIdResponse403,
        GetV1CollectionsCollectionIdResponse404,
        GetV1CollectionsCollectionIdResponse422,
        GetV1CollectionsCollectionIdResponse429,
        GetV1CollectionsCollectionIdResponse500,
        GetV1CollectionsCollectionIdResponse502,
        GetV1CollectionsCollectionIdResponse503,
        GetV1CollectionsCollectionIdResponse504,
    ]
]:
    """Get collection items by id

     Get all resources that belong to an existing collection by collection id.

    Args:
        collection_id (str):  Example: cmeswvejx000cd2940jxl90rm.
        sort_by (Union[Unset, GetV1CollectionsCollectionIdSortBy]): Sort the collection items
            either by the time they were added at descendingly or by Ayah key.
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
        Response[Union[GetV1CollectionsCollectionIdResponse200, GetV1CollectionsCollectionIdResponse400, GetV1CollectionsCollectionIdResponse401, GetV1CollectionsCollectionIdResponse403, GetV1CollectionsCollectionIdResponse404, GetV1CollectionsCollectionIdResponse422, GetV1CollectionsCollectionIdResponse429, GetV1CollectionsCollectionIdResponse500, GetV1CollectionsCollectionIdResponse502, GetV1CollectionsCollectionIdResponse503, GetV1CollectionsCollectionIdResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        sort_by=sort_by,
        last=last,
        first=first,
        after=after,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    sort_by: Union[Unset, GetV1CollectionsCollectionIdSortBy] = UNSET,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1CollectionsCollectionIdResponse200,
        GetV1CollectionsCollectionIdResponse400,
        GetV1CollectionsCollectionIdResponse401,
        GetV1CollectionsCollectionIdResponse403,
        GetV1CollectionsCollectionIdResponse404,
        GetV1CollectionsCollectionIdResponse422,
        GetV1CollectionsCollectionIdResponse429,
        GetV1CollectionsCollectionIdResponse500,
        GetV1CollectionsCollectionIdResponse502,
        GetV1CollectionsCollectionIdResponse503,
        GetV1CollectionsCollectionIdResponse504,
    ]
]:
    """Get collection items by id

     Get all resources that belong to an existing collection by collection id.

    Args:
        collection_id (str):  Example: cmeswvejx000cd2940jxl90rm.
        sort_by (Union[Unset, GetV1CollectionsCollectionIdSortBy]): Sort the collection items
            either by the time they were added at descendingly or by Ayah key.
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
        Union[GetV1CollectionsCollectionIdResponse200, GetV1CollectionsCollectionIdResponse400, GetV1CollectionsCollectionIdResponse401, GetV1CollectionsCollectionIdResponse403, GetV1CollectionsCollectionIdResponse404, GetV1CollectionsCollectionIdResponse422, GetV1CollectionsCollectionIdResponse429, GetV1CollectionsCollectionIdResponse500, GetV1CollectionsCollectionIdResponse502, GetV1CollectionsCollectionIdResponse503, GetV1CollectionsCollectionIdResponse504]
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            sort_by=sort_by,
            last=last,
            first=first,
            after=after,
            before=before,
        )
    ).parsed
