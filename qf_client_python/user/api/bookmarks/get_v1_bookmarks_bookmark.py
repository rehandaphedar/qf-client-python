from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_bookmarks_bookmark_mushaf import GetV1BookmarksBookmarkMushaf
from ...models.get_v1_bookmarks_bookmark_response_200 import (
    GetV1BookmarksBookmarkResponse200,
)
from ...models.get_v1_bookmarks_bookmark_response_400 import (
    GetV1BookmarksBookmarkResponse400,
)
from ...models.get_v1_bookmarks_bookmark_response_401 import (
    GetV1BookmarksBookmarkResponse401,
)
from ...models.get_v1_bookmarks_bookmark_response_403 import (
    GetV1BookmarksBookmarkResponse403,
)
from ...models.get_v1_bookmarks_bookmark_response_404 import (
    GetV1BookmarksBookmarkResponse404,
)
from ...models.get_v1_bookmarks_bookmark_response_422 import (
    GetV1BookmarksBookmarkResponse422,
)
from ...models.get_v1_bookmarks_bookmark_response_429 import (
    GetV1BookmarksBookmarkResponse429,
)
from ...models.get_v1_bookmarks_bookmark_response_500 import (
    GetV1BookmarksBookmarkResponse500,
)
from ...models.get_v1_bookmarks_bookmark_response_502 import (
    GetV1BookmarksBookmarkResponse502,
)
from ...models.get_v1_bookmarks_bookmark_response_503 import (
    GetV1BookmarksBookmarkResponse503,
)
from ...models.get_v1_bookmarks_bookmark_response_504 import (
    GetV1BookmarksBookmarkResponse504,
)
from ...models.get_v1_bookmarks_bookmark_type import GetV1BookmarksBookmarkType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    key: int,
    type_: Union[Unset, GetV1BookmarksBookmarkType] = GetV1BookmarksBookmarkType.AYAH,
    verse_number: Union[Unset, int] = UNSET,
    mushaf: GetV1BookmarksBookmarkMushaf,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["key"] = key

    json_type_: Union[Unset, str] = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["verseNumber"] = verse_number

    json_mushaf = mushaf.value
    params["mushaf"] = json_mushaf

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/bookmarks/bookmark",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1BookmarksBookmarkResponse200,
        GetV1BookmarksBookmarkResponse400,
        GetV1BookmarksBookmarkResponse401,
        GetV1BookmarksBookmarkResponse403,
        GetV1BookmarksBookmarkResponse404,
        GetV1BookmarksBookmarkResponse422,
        GetV1BookmarksBookmarkResponse429,
        GetV1BookmarksBookmarkResponse500,
        GetV1BookmarksBookmarkResponse502,
        GetV1BookmarksBookmarkResponse503,
        GetV1BookmarksBookmarkResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1BookmarksBookmarkResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1BookmarksBookmarkResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1BookmarksBookmarkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1BookmarksBookmarkResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1BookmarksBookmarkResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1BookmarksBookmarkResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1BookmarksBookmarkResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1BookmarksBookmarkResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1BookmarksBookmarkResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1BookmarksBookmarkResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1BookmarksBookmarkResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1BookmarksBookmarkResponse200,
        GetV1BookmarksBookmarkResponse400,
        GetV1BookmarksBookmarkResponse401,
        GetV1BookmarksBookmarkResponse403,
        GetV1BookmarksBookmarkResponse404,
        GetV1BookmarksBookmarkResponse422,
        GetV1BookmarksBookmarkResponse429,
        GetV1BookmarksBookmarkResponse500,
        GetV1BookmarksBookmarkResponse502,
        GetV1BookmarksBookmarkResponse503,
        GetV1BookmarksBookmarkResponse504,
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
    key: int,
    type_: Union[Unset, GetV1BookmarksBookmarkType] = GetV1BookmarksBookmarkType.AYAH,
    verse_number: Union[Unset, int] = UNSET,
    mushaf: GetV1BookmarksBookmarkMushaf,
) -> Response[
    Union[
        GetV1BookmarksBookmarkResponse200,
        GetV1BookmarksBookmarkResponse400,
        GetV1BookmarksBookmarkResponse401,
        GetV1BookmarksBookmarkResponse403,
        GetV1BookmarksBookmarkResponse404,
        GetV1BookmarksBookmarkResponse422,
        GetV1BookmarksBookmarkResponse429,
        GetV1BookmarksBookmarkResponse500,
        GetV1BookmarksBookmarkResponse502,
        GetV1BookmarksBookmarkResponse503,
        GetV1BookmarksBookmarkResponse504,
    ]
]:
    """Get bookmark

     Get a bookmark by details

    Args:
        key (int): Surah, Juz or page number. Example: 2.
        type_ (Union[Unset, GetV1BookmarksBookmarkType]): The bookmark type. Default:
            GetV1BookmarksBookmarkType.AYAH.
        verse_number (Union[Unset, int]): The Ayah number of the bookmark
        mushaf (GetV1BookmarksBookmarkMushaf): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1BookmarksBookmarkResponse200, GetV1BookmarksBookmarkResponse400, GetV1BookmarksBookmarkResponse401, GetV1BookmarksBookmarkResponse403, GetV1BookmarksBookmarkResponse404, GetV1BookmarksBookmarkResponse422, GetV1BookmarksBookmarkResponse429, GetV1BookmarksBookmarkResponse500, GetV1BookmarksBookmarkResponse502, GetV1BookmarksBookmarkResponse503, GetV1BookmarksBookmarkResponse504]]
    """

    kwargs = _get_kwargs(
        key=key,
        type_=type_,
        verse_number=verse_number,
        mushaf=mushaf,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    key: int,
    type_: Union[Unset, GetV1BookmarksBookmarkType] = GetV1BookmarksBookmarkType.AYAH,
    verse_number: Union[Unset, int] = UNSET,
    mushaf: GetV1BookmarksBookmarkMushaf,
) -> Optional[
    Union[
        GetV1BookmarksBookmarkResponse200,
        GetV1BookmarksBookmarkResponse400,
        GetV1BookmarksBookmarkResponse401,
        GetV1BookmarksBookmarkResponse403,
        GetV1BookmarksBookmarkResponse404,
        GetV1BookmarksBookmarkResponse422,
        GetV1BookmarksBookmarkResponse429,
        GetV1BookmarksBookmarkResponse500,
        GetV1BookmarksBookmarkResponse502,
        GetV1BookmarksBookmarkResponse503,
        GetV1BookmarksBookmarkResponse504,
    ]
]:
    """Get bookmark

     Get a bookmark by details

    Args:
        key (int): Surah, Juz or page number. Example: 2.
        type_ (Union[Unset, GetV1BookmarksBookmarkType]): The bookmark type. Default:
            GetV1BookmarksBookmarkType.AYAH.
        verse_number (Union[Unset, int]): The Ayah number of the bookmark
        mushaf (GetV1BookmarksBookmarkMushaf): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1BookmarksBookmarkResponse200, GetV1BookmarksBookmarkResponse400, GetV1BookmarksBookmarkResponse401, GetV1BookmarksBookmarkResponse403, GetV1BookmarksBookmarkResponse404, GetV1BookmarksBookmarkResponse422, GetV1BookmarksBookmarkResponse429, GetV1BookmarksBookmarkResponse500, GetV1BookmarksBookmarkResponse502, GetV1BookmarksBookmarkResponse503, GetV1BookmarksBookmarkResponse504]
    """

    return sync_detailed(
        client=client,
        key=key,
        type_=type_,
        verse_number=verse_number,
        mushaf=mushaf,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    key: int,
    type_: Union[Unset, GetV1BookmarksBookmarkType] = GetV1BookmarksBookmarkType.AYAH,
    verse_number: Union[Unset, int] = UNSET,
    mushaf: GetV1BookmarksBookmarkMushaf,
) -> Response[
    Union[
        GetV1BookmarksBookmarkResponse200,
        GetV1BookmarksBookmarkResponse400,
        GetV1BookmarksBookmarkResponse401,
        GetV1BookmarksBookmarkResponse403,
        GetV1BookmarksBookmarkResponse404,
        GetV1BookmarksBookmarkResponse422,
        GetV1BookmarksBookmarkResponse429,
        GetV1BookmarksBookmarkResponse500,
        GetV1BookmarksBookmarkResponse502,
        GetV1BookmarksBookmarkResponse503,
        GetV1BookmarksBookmarkResponse504,
    ]
]:
    """Get bookmark

     Get a bookmark by details

    Args:
        key (int): Surah, Juz or page number. Example: 2.
        type_ (Union[Unset, GetV1BookmarksBookmarkType]): The bookmark type. Default:
            GetV1BookmarksBookmarkType.AYAH.
        verse_number (Union[Unset, int]): The Ayah number of the bookmark
        mushaf (GetV1BookmarksBookmarkMushaf): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1BookmarksBookmarkResponse200, GetV1BookmarksBookmarkResponse400, GetV1BookmarksBookmarkResponse401, GetV1BookmarksBookmarkResponse403, GetV1BookmarksBookmarkResponse404, GetV1BookmarksBookmarkResponse422, GetV1BookmarksBookmarkResponse429, GetV1BookmarksBookmarkResponse500, GetV1BookmarksBookmarkResponse502, GetV1BookmarksBookmarkResponse503, GetV1BookmarksBookmarkResponse504]]
    """

    kwargs = _get_kwargs(
        key=key,
        type_=type_,
        verse_number=verse_number,
        mushaf=mushaf,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    key: int,
    type_: Union[Unset, GetV1BookmarksBookmarkType] = GetV1BookmarksBookmarkType.AYAH,
    verse_number: Union[Unset, int] = UNSET,
    mushaf: GetV1BookmarksBookmarkMushaf,
) -> Optional[
    Union[
        GetV1BookmarksBookmarkResponse200,
        GetV1BookmarksBookmarkResponse400,
        GetV1BookmarksBookmarkResponse401,
        GetV1BookmarksBookmarkResponse403,
        GetV1BookmarksBookmarkResponse404,
        GetV1BookmarksBookmarkResponse422,
        GetV1BookmarksBookmarkResponse429,
        GetV1BookmarksBookmarkResponse500,
        GetV1BookmarksBookmarkResponse502,
        GetV1BookmarksBookmarkResponse503,
        GetV1BookmarksBookmarkResponse504,
    ]
]:
    """Get bookmark

     Get a bookmark by details

    Args:
        key (int): Surah, Juz or page number. Example: 2.
        type_ (Union[Unset, GetV1BookmarksBookmarkType]): The bookmark type. Default:
            GetV1BookmarksBookmarkType.AYAH.
        verse_number (Union[Unset, int]): The Ayah number of the bookmark
        mushaf (GetV1BookmarksBookmarkMushaf): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1BookmarksBookmarkResponse200, GetV1BookmarksBookmarkResponse400, GetV1BookmarksBookmarkResponse401, GetV1BookmarksBookmarkResponse403, GetV1BookmarksBookmarkResponse404, GetV1BookmarksBookmarkResponse422, GetV1BookmarksBookmarkResponse429, GetV1BookmarksBookmarkResponse500, GetV1BookmarksBookmarkResponse502, GetV1BookmarksBookmarkResponse503, GetV1BookmarksBookmarkResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            key=key,
            type_=type_,
            verse_number=verse_number,
            mushaf=mushaf,
        )
    ).parsed
