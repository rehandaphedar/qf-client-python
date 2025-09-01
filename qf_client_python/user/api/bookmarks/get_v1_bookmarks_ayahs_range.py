from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_bookmarks_ayahs_range_mushaf_id import (
    GetV1BookmarksAyahsRangeMushafId,
)
from ...models.get_v1_bookmarks_ayahs_range_response_200 import (
    GetV1BookmarksAyahsRangeResponse200,
)
from ...models.get_v1_bookmarks_ayahs_range_response_400 import (
    GetV1BookmarksAyahsRangeResponse400,
)
from ...models.get_v1_bookmarks_ayahs_range_response_401 import (
    GetV1BookmarksAyahsRangeResponse401,
)
from ...models.get_v1_bookmarks_ayahs_range_response_403 import (
    GetV1BookmarksAyahsRangeResponse403,
)
from ...models.get_v1_bookmarks_ayahs_range_response_404 import (
    GetV1BookmarksAyahsRangeResponse404,
)
from ...models.get_v1_bookmarks_ayahs_range_response_422 import (
    GetV1BookmarksAyahsRangeResponse422,
)
from ...models.get_v1_bookmarks_ayahs_range_response_429 import (
    GetV1BookmarksAyahsRangeResponse429,
)
from ...models.get_v1_bookmarks_ayahs_range_response_500 import (
    GetV1BookmarksAyahsRangeResponse500,
)
from ...models.get_v1_bookmarks_ayahs_range_response_502 import (
    GetV1BookmarksAyahsRangeResponse502,
)
from ...models.get_v1_bookmarks_ayahs_range_response_503 import (
    GetV1BookmarksAyahsRangeResponse503,
)
from ...models.get_v1_bookmarks_ayahs_range_response_504 import (
    GetV1BookmarksAyahsRangeResponse504,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    chapter_number: int,
    range_start_ayah_number: int,
    range_end_ayah_number: int,
    mushaf_id: GetV1BookmarksAyahsRangeMushafId,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["chapterNumber"] = chapter_number

    params["rangeStartAyahNumber"] = range_start_ayah_number

    params["rangeEndAyahNumber"] = range_end_ayah_number

    json_mushaf_id = mushaf_id.value
    params["mushafId"] = json_mushaf_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/bookmarks/ayahs-range",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1BookmarksAyahsRangeResponse200,
        GetV1BookmarksAyahsRangeResponse400,
        GetV1BookmarksAyahsRangeResponse401,
        GetV1BookmarksAyahsRangeResponse403,
        GetV1BookmarksAyahsRangeResponse404,
        GetV1BookmarksAyahsRangeResponse422,
        GetV1BookmarksAyahsRangeResponse429,
        GetV1BookmarksAyahsRangeResponse500,
        GetV1BookmarksAyahsRangeResponse502,
        GetV1BookmarksAyahsRangeResponse503,
        GetV1BookmarksAyahsRangeResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1BookmarksAyahsRangeResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1BookmarksAyahsRangeResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1BookmarksAyahsRangeResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1BookmarksAyahsRangeResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1BookmarksAyahsRangeResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1BookmarksAyahsRangeResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1BookmarksAyahsRangeResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1BookmarksAyahsRangeResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1BookmarksAyahsRangeResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1BookmarksAyahsRangeResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1BookmarksAyahsRangeResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1BookmarksAyahsRangeResponse200,
        GetV1BookmarksAyahsRangeResponse400,
        GetV1BookmarksAyahsRangeResponse401,
        GetV1BookmarksAyahsRangeResponse403,
        GetV1BookmarksAyahsRangeResponse404,
        GetV1BookmarksAyahsRangeResponse422,
        GetV1BookmarksAyahsRangeResponse429,
        GetV1BookmarksAyahsRangeResponse500,
        GetV1BookmarksAyahsRangeResponse502,
        GetV1BookmarksAyahsRangeResponse503,
        GetV1BookmarksAyahsRangeResponse504,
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
    chapter_number: int,
    range_start_ayah_number: int,
    range_end_ayah_number: int,
    mushaf_id: GetV1BookmarksAyahsRangeMushafId,
) -> Response[
    Union[
        GetV1BookmarksAyahsRangeResponse200,
        GetV1BookmarksAyahsRangeResponse400,
        GetV1BookmarksAyahsRangeResponse401,
        GetV1BookmarksAyahsRangeResponse403,
        GetV1BookmarksAyahsRangeResponse404,
        GetV1BookmarksAyahsRangeResponse422,
        GetV1BookmarksAyahsRangeResponse429,
        GetV1BookmarksAyahsRangeResponse500,
        GetV1BookmarksAyahsRangeResponse502,
        GetV1BookmarksAyahsRangeResponse503,
        GetV1BookmarksAyahsRangeResponse504,
    ]
]:
    """Get bookmarks within a range of Ayahs

     Get all bookmarks within a specific Ayahs range.

    Args:
        chapter_number (int): The number of the Surah that the Ayahs range belong to.
        range_start_ayah_number (int): The Ayah number at which the range starts.
        range_end_ayah_number (int): The Ayah number at which the range ends.
        mushaf_id (GetV1BookmarksAyahsRangeMushafId): The id of the Mushaf being used.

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
        Response[Union[GetV1BookmarksAyahsRangeResponse200, GetV1BookmarksAyahsRangeResponse400, GetV1BookmarksAyahsRangeResponse401, GetV1BookmarksAyahsRangeResponse403, GetV1BookmarksAyahsRangeResponse404, GetV1BookmarksAyahsRangeResponse422, GetV1BookmarksAyahsRangeResponse429, GetV1BookmarksAyahsRangeResponse500, GetV1BookmarksAyahsRangeResponse502, GetV1BookmarksAyahsRangeResponse503, GetV1BookmarksAyahsRangeResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        range_start_ayah_number=range_start_ayah_number,
        range_end_ayah_number=range_end_ayah_number,
        mushaf_id=mushaf_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: int,
    range_start_ayah_number: int,
    range_end_ayah_number: int,
    mushaf_id: GetV1BookmarksAyahsRangeMushafId,
) -> Optional[
    Union[
        GetV1BookmarksAyahsRangeResponse200,
        GetV1BookmarksAyahsRangeResponse400,
        GetV1BookmarksAyahsRangeResponse401,
        GetV1BookmarksAyahsRangeResponse403,
        GetV1BookmarksAyahsRangeResponse404,
        GetV1BookmarksAyahsRangeResponse422,
        GetV1BookmarksAyahsRangeResponse429,
        GetV1BookmarksAyahsRangeResponse500,
        GetV1BookmarksAyahsRangeResponse502,
        GetV1BookmarksAyahsRangeResponse503,
        GetV1BookmarksAyahsRangeResponse504,
    ]
]:
    """Get bookmarks within a range of Ayahs

     Get all bookmarks within a specific Ayahs range.

    Args:
        chapter_number (int): The number of the Surah that the Ayahs range belong to.
        range_start_ayah_number (int): The Ayah number at which the range starts.
        range_end_ayah_number (int): The Ayah number at which the range ends.
        mushaf_id (GetV1BookmarksAyahsRangeMushafId): The id of the Mushaf being used.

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
        Union[GetV1BookmarksAyahsRangeResponse200, GetV1BookmarksAyahsRangeResponse400, GetV1BookmarksAyahsRangeResponse401, GetV1BookmarksAyahsRangeResponse403, GetV1BookmarksAyahsRangeResponse404, GetV1BookmarksAyahsRangeResponse422, GetV1BookmarksAyahsRangeResponse429, GetV1BookmarksAyahsRangeResponse500, GetV1BookmarksAyahsRangeResponse502, GetV1BookmarksAyahsRangeResponse503, GetV1BookmarksAyahsRangeResponse504]
    """

    return sync_detailed(
        client=client,
        chapter_number=chapter_number,
        range_start_ayah_number=range_start_ayah_number,
        range_end_ayah_number=range_end_ayah_number,
        mushaf_id=mushaf_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: int,
    range_start_ayah_number: int,
    range_end_ayah_number: int,
    mushaf_id: GetV1BookmarksAyahsRangeMushafId,
) -> Response[
    Union[
        GetV1BookmarksAyahsRangeResponse200,
        GetV1BookmarksAyahsRangeResponse400,
        GetV1BookmarksAyahsRangeResponse401,
        GetV1BookmarksAyahsRangeResponse403,
        GetV1BookmarksAyahsRangeResponse404,
        GetV1BookmarksAyahsRangeResponse422,
        GetV1BookmarksAyahsRangeResponse429,
        GetV1BookmarksAyahsRangeResponse500,
        GetV1BookmarksAyahsRangeResponse502,
        GetV1BookmarksAyahsRangeResponse503,
        GetV1BookmarksAyahsRangeResponse504,
    ]
]:
    """Get bookmarks within a range of Ayahs

     Get all bookmarks within a specific Ayahs range.

    Args:
        chapter_number (int): The number of the Surah that the Ayahs range belong to.
        range_start_ayah_number (int): The Ayah number at which the range starts.
        range_end_ayah_number (int): The Ayah number at which the range ends.
        mushaf_id (GetV1BookmarksAyahsRangeMushafId): The id of the Mushaf being used.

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
        Response[Union[GetV1BookmarksAyahsRangeResponse200, GetV1BookmarksAyahsRangeResponse400, GetV1BookmarksAyahsRangeResponse401, GetV1BookmarksAyahsRangeResponse403, GetV1BookmarksAyahsRangeResponse404, GetV1BookmarksAyahsRangeResponse422, GetV1BookmarksAyahsRangeResponse429, GetV1BookmarksAyahsRangeResponse500, GetV1BookmarksAyahsRangeResponse502, GetV1BookmarksAyahsRangeResponse503, GetV1BookmarksAyahsRangeResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        range_start_ayah_number=range_start_ayah_number,
        range_end_ayah_number=range_end_ayah_number,
        mushaf_id=mushaf_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: int,
    range_start_ayah_number: int,
    range_end_ayah_number: int,
    mushaf_id: GetV1BookmarksAyahsRangeMushafId,
) -> Optional[
    Union[
        GetV1BookmarksAyahsRangeResponse200,
        GetV1BookmarksAyahsRangeResponse400,
        GetV1BookmarksAyahsRangeResponse401,
        GetV1BookmarksAyahsRangeResponse403,
        GetV1BookmarksAyahsRangeResponse404,
        GetV1BookmarksAyahsRangeResponse422,
        GetV1BookmarksAyahsRangeResponse429,
        GetV1BookmarksAyahsRangeResponse500,
        GetV1BookmarksAyahsRangeResponse502,
        GetV1BookmarksAyahsRangeResponse503,
        GetV1BookmarksAyahsRangeResponse504,
    ]
]:
    """Get bookmarks within a range of Ayahs

     Get all bookmarks within a specific Ayahs range.

    Args:
        chapter_number (int): The number of the Surah that the Ayahs range belong to.
        range_start_ayah_number (int): The Ayah number at which the range starts.
        range_end_ayah_number (int): The Ayah number at which the range ends.
        mushaf_id (GetV1BookmarksAyahsRangeMushafId): The id of the Mushaf being used.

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
        Union[GetV1BookmarksAyahsRangeResponse200, GetV1BookmarksAyahsRangeResponse400, GetV1BookmarksAyahsRangeResponse401, GetV1BookmarksAyahsRangeResponse403, GetV1BookmarksAyahsRangeResponse404, GetV1BookmarksAyahsRangeResponse422, GetV1BookmarksAyahsRangeResponse429, GetV1BookmarksAyahsRangeResponse500, GetV1BookmarksAyahsRangeResponse502, GetV1BookmarksAyahsRangeResponse503, GetV1BookmarksAyahsRangeResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            chapter_number=chapter_number,
            range_start_ayah_number=range_start_ayah_number,
            range_end_ayah_number=range_end_ayah_number,
            mushaf_id=mushaf_id,
        )
    ).parsed
