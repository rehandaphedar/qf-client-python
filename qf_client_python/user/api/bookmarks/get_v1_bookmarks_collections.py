from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_bookmarks_collections_mushaf_id import (
    GetV1BookmarksCollectionsMushafId,
)
from ...models.get_v1_bookmarks_collections_response_200 import (
    GetV1BookmarksCollectionsResponse200,
)
from ...models.get_v1_bookmarks_collections_response_400 import (
    GetV1BookmarksCollectionsResponse400,
)
from ...models.get_v1_bookmarks_collections_response_401 import (
    GetV1BookmarksCollectionsResponse401,
)
from ...models.get_v1_bookmarks_collections_response_403 import (
    GetV1BookmarksCollectionsResponse403,
)
from ...models.get_v1_bookmarks_collections_response_404 import (
    GetV1BookmarksCollectionsResponse404,
)
from ...models.get_v1_bookmarks_collections_response_422 import (
    GetV1BookmarksCollectionsResponse422,
)
from ...models.get_v1_bookmarks_collections_response_429 import (
    GetV1BookmarksCollectionsResponse429,
)
from ...models.get_v1_bookmarks_collections_response_500 import (
    GetV1BookmarksCollectionsResponse500,
)
from ...models.get_v1_bookmarks_collections_response_502 import (
    GetV1BookmarksCollectionsResponse502,
)
from ...models.get_v1_bookmarks_collections_response_503 import (
    GetV1BookmarksCollectionsResponse503,
)
from ...models.get_v1_bookmarks_collections_response_504 import (
    GetV1BookmarksCollectionsResponse504,
)
from ...models.get_v1_bookmarks_collections_type import GetV1BookmarksCollectionsType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    key: float,
    type_: Union[
        Unset, GetV1BookmarksCollectionsType
    ] = GetV1BookmarksCollectionsType.AYAH,
    mushaf_id: GetV1BookmarksCollectionsMushafId,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["key"] = key

    json_type_: Union[Unset, str] = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    json_mushaf_id = mushaf_id.value
    params["mushafId"] = json_mushaf_id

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
        "url": "/v1/bookmarks/collections",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1BookmarksCollectionsResponse200,
        GetV1BookmarksCollectionsResponse400,
        GetV1BookmarksCollectionsResponse401,
        GetV1BookmarksCollectionsResponse403,
        GetV1BookmarksCollectionsResponse404,
        GetV1BookmarksCollectionsResponse422,
        GetV1BookmarksCollectionsResponse429,
        GetV1BookmarksCollectionsResponse500,
        GetV1BookmarksCollectionsResponse502,
        GetV1BookmarksCollectionsResponse503,
        GetV1BookmarksCollectionsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1BookmarksCollectionsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1BookmarksCollectionsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1BookmarksCollectionsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1BookmarksCollectionsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1BookmarksCollectionsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1BookmarksCollectionsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1BookmarksCollectionsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1BookmarksCollectionsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1BookmarksCollectionsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1BookmarksCollectionsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1BookmarksCollectionsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1BookmarksCollectionsResponse200,
        GetV1BookmarksCollectionsResponse400,
        GetV1BookmarksCollectionsResponse401,
        GetV1BookmarksCollectionsResponse403,
        GetV1BookmarksCollectionsResponse404,
        GetV1BookmarksCollectionsResponse422,
        GetV1BookmarksCollectionsResponse429,
        GetV1BookmarksCollectionsResponse500,
        GetV1BookmarksCollectionsResponse502,
        GetV1BookmarksCollectionsResponse503,
        GetV1BookmarksCollectionsResponse504,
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
    key: float,
    type_: Union[
        Unset, GetV1BookmarksCollectionsType
    ] = GetV1BookmarksCollectionsType.AYAH,
    mushaf_id: GetV1BookmarksCollectionsMushafId,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1BookmarksCollectionsResponse200,
        GetV1BookmarksCollectionsResponse400,
        GetV1BookmarksCollectionsResponse401,
        GetV1BookmarksCollectionsResponse403,
        GetV1BookmarksCollectionsResponse404,
        GetV1BookmarksCollectionsResponse422,
        GetV1BookmarksCollectionsResponse429,
        GetV1BookmarksCollectionsResponse500,
        GetV1BookmarksCollectionsResponse502,
        GetV1BookmarksCollectionsResponse503,
        GetV1BookmarksCollectionsResponse504,
    ]
]:
    """Get bookmark collections

     Get all collections that a bookmark belongs to by bookmark details.

    Args:
        key (float): Surah, Juz or page number.
        type_ (Union[Unset, GetV1BookmarksCollectionsType]): The bookmark type. Default:
            GetV1BookmarksCollectionsType.AYAH.
        mushaf_id (GetV1BookmarksCollectionsMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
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
        Response[Union[GetV1BookmarksCollectionsResponse200, GetV1BookmarksCollectionsResponse400, GetV1BookmarksCollectionsResponse401, GetV1BookmarksCollectionsResponse403, GetV1BookmarksCollectionsResponse404, GetV1BookmarksCollectionsResponse422, GetV1BookmarksCollectionsResponse429, GetV1BookmarksCollectionsResponse500, GetV1BookmarksCollectionsResponse502, GetV1BookmarksCollectionsResponse503, GetV1BookmarksCollectionsResponse504]]
    """

    kwargs = _get_kwargs(
        key=key,
        type_=type_,
        mushaf_id=mushaf_id,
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
    key: float,
    type_: Union[
        Unset, GetV1BookmarksCollectionsType
    ] = GetV1BookmarksCollectionsType.AYAH,
    mushaf_id: GetV1BookmarksCollectionsMushafId,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1BookmarksCollectionsResponse200,
        GetV1BookmarksCollectionsResponse400,
        GetV1BookmarksCollectionsResponse401,
        GetV1BookmarksCollectionsResponse403,
        GetV1BookmarksCollectionsResponse404,
        GetV1BookmarksCollectionsResponse422,
        GetV1BookmarksCollectionsResponse429,
        GetV1BookmarksCollectionsResponse500,
        GetV1BookmarksCollectionsResponse502,
        GetV1BookmarksCollectionsResponse503,
        GetV1BookmarksCollectionsResponse504,
    ]
]:
    """Get bookmark collections

     Get all collections that a bookmark belongs to by bookmark details.

    Args:
        key (float): Surah, Juz or page number.
        type_ (Union[Unset, GetV1BookmarksCollectionsType]): The bookmark type. Default:
            GetV1BookmarksCollectionsType.AYAH.
        mushaf_id (GetV1BookmarksCollectionsMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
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
        Union[GetV1BookmarksCollectionsResponse200, GetV1BookmarksCollectionsResponse400, GetV1BookmarksCollectionsResponse401, GetV1BookmarksCollectionsResponse403, GetV1BookmarksCollectionsResponse404, GetV1BookmarksCollectionsResponse422, GetV1BookmarksCollectionsResponse429, GetV1BookmarksCollectionsResponse500, GetV1BookmarksCollectionsResponse502, GetV1BookmarksCollectionsResponse503, GetV1BookmarksCollectionsResponse504]
    """

    return sync_detailed(
        client=client,
        key=key,
        type_=type_,
        mushaf_id=mushaf_id,
        last=last,
        first=first,
        after=after,
        before=before,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    key: float,
    type_: Union[
        Unset, GetV1BookmarksCollectionsType
    ] = GetV1BookmarksCollectionsType.AYAH,
    mushaf_id: GetV1BookmarksCollectionsMushafId,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        GetV1BookmarksCollectionsResponse200,
        GetV1BookmarksCollectionsResponse400,
        GetV1BookmarksCollectionsResponse401,
        GetV1BookmarksCollectionsResponse403,
        GetV1BookmarksCollectionsResponse404,
        GetV1BookmarksCollectionsResponse422,
        GetV1BookmarksCollectionsResponse429,
        GetV1BookmarksCollectionsResponse500,
        GetV1BookmarksCollectionsResponse502,
        GetV1BookmarksCollectionsResponse503,
        GetV1BookmarksCollectionsResponse504,
    ]
]:
    """Get bookmark collections

     Get all collections that a bookmark belongs to by bookmark details.

    Args:
        key (float): Surah, Juz or page number.
        type_ (Union[Unset, GetV1BookmarksCollectionsType]): The bookmark type. Default:
            GetV1BookmarksCollectionsType.AYAH.
        mushaf_id (GetV1BookmarksCollectionsMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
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
        Response[Union[GetV1BookmarksCollectionsResponse200, GetV1BookmarksCollectionsResponse400, GetV1BookmarksCollectionsResponse401, GetV1BookmarksCollectionsResponse403, GetV1BookmarksCollectionsResponse404, GetV1BookmarksCollectionsResponse422, GetV1BookmarksCollectionsResponse429, GetV1BookmarksCollectionsResponse500, GetV1BookmarksCollectionsResponse502, GetV1BookmarksCollectionsResponse503, GetV1BookmarksCollectionsResponse504]]
    """

    kwargs = _get_kwargs(
        key=key,
        type_=type_,
        mushaf_id=mushaf_id,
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
    key: float,
    type_: Union[
        Unset, GetV1BookmarksCollectionsType
    ] = GetV1BookmarksCollectionsType.AYAH,
    mushaf_id: GetV1BookmarksCollectionsMushafId,
    last: Union[Unset, int] = UNSET,
    first: Union[Unset, int] = UNSET,
    after: Union[Unset, str] = UNSET,
    before: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        GetV1BookmarksCollectionsResponse200,
        GetV1BookmarksCollectionsResponse400,
        GetV1BookmarksCollectionsResponse401,
        GetV1BookmarksCollectionsResponse403,
        GetV1BookmarksCollectionsResponse404,
        GetV1BookmarksCollectionsResponse422,
        GetV1BookmarksCollectionsResponse429,
        GetV1BookmarksCollectionsResponse500,
        GetV1BookmarksCollectionsResponse502,
        GetV1BookmarksCollectionsResponse503,
        GetV1BookmarksCollectionsResponse504,
    ]
]:
    """Get bookmark collections

     Get all collections that a bookmark belongs to by bookmark details.

    Args:
        key (float): Surah, Juz or page number.
        type_ (Union[Unset, GetV1BookmarksCollectionsType]): The bookmark type. Default:
            GetV1BookmarksCollectionsType.AYAH.
        mushaf_id (GetV1BookmarksCollectionsMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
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
        Union[GetV1BookmarksCollectionsResponse200, GetV1BookmarksCollectionsResponse400, GetV1BookmarksCollectionsResponse401, GetV1BookmarksCollectionsResponse403, GetV1BookmarksCollectionsResponse404, GetV1BookmarksCollectionsResponse422, GetV1BookmarksCollectionsResponse429, GetV1BookmarksCollectionsResponse500, GetV1BookmarksCollectionsResponse502, GetV1BookmarksCollectionsResponse503, GetV1BookmarksCollectionsResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            key=key,
            type_=type_,
            mushaf_id=mushaf_id,
            last=last,
            first=first,
            after=after,
            before=before,
        )
    ).parsed
