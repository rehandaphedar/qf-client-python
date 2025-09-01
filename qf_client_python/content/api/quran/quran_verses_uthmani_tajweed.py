from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quran_verses_uthmani_tajweed_response_200 import (
    QuranVersesUthmaniTajweedResponse200,
)
from ...models.quran_verses_uthmani_tajweed_response_400 import (
    QuranVersesUthmaniTajweedResponse400,
)
from ...models.quran_verses_uthmani_tajweed_response_401 import (
    QuranVersesUthmaniTajweedResponse401,
)
from ...models.quran_verses_uthmani_tajweed_response_403 import (
    QuranVersesUthmaniTajweedResponse403,
)
from ...models.quran_verses_uthmani_tajweed_response_404 import (
    QuranVersesUthmaniTajweedResponse404,
)
from ...models.quran_verses_uthmani_tajweed_response_422 import (
    QuranVersesUthmaniTajweedResponse422,
)
from ...models.quran_verses_uthmani_tajweed_response_429 import (
    QuranVersesUthmaniTajweedResponse429,
)
from ...models.quran_verses_uthmani_tajweed_response_500 import (
    QuranVersesUthmaniTajweedResponse500,
)
from ...models.quran_verses_uthmani_tajweed_response_502 import (
    QuranVersesUthmaniTajweedResponse502,
)
from ...models.quran_verses_uthmani_tajweed_response_503 import (
    QuranVersesUthmaniTajweedResponse503,
)
from ...models.quran_verses_uthmani_tajweed_response_504 import (
    QuranVersesUthmaniTajweedResponse504,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["chapter_number"] = chapter_number

    params["juz_number"] = juz_number

    params["page_number"] = page_number

    params["hizb_number"] = hizb_number

    params["rub_el_hizb_number"] = rub_el_hizb_number

    params["verse_key"] = verse_key

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quran/verses/uthmani_tajweed",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        QuranVersesUthmaniTajweedResponse200,
        QuranVersesUthmaniTajweedResponse400,
        QuranVersesUthmaniTajweedResponse401,
        QuranVersesUthmaniTajweedResponse403,
        QuranVersesUthmaniTajweedResponse404,
        QuranVersesUthmaniTajweedResponse422,
        QuranVersesUthmaniTajweedResponse429,
        QuranVersesUthmaniTajweedResponse500,
        QuranVersesUthmaniTajweedResponse502,
        QuranVersesUthmaniTajweedResponse503,
        QuranVersesUthmaniTajweedResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = QuranVersesUthmaniTajweedResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = QuranVersesUthmaniTajweedResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = QuranVersesUthmaniTajweedResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = QuranVersesUthmaniTajweedResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = QuranVersesUthmaniTajweedResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = QuranVersesUthmaniTajweedResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = QuranVersesUthmaniTajweedResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = QuranVersesUthmaniTajweedResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = QuranVersesUthmaniTajweedResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = QuranVersesUthmaniTajweedResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = QuranVersesUthmaniTajweedResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        QuranVersesUthmaniTajweedResponse200,
        QuranVersesUthmaniTajweedResponse400,
        QuranVersesUthmaniTajweedResponse401,
        QuranVersesUthmaniTajweedResponse403,
        QuranVersesUthmaniTajweedResponse404,
        QuranVersesUthmaniTajweedResponse422,
        QuranVersesUthmaniTajweedResponse429,
        QuranVersesUthmaniTajweedResponse500,
        QuranVersesUthmaniTajweedResponse502,
        QuranVersesUthmaniTajweedResponse503,
        QuranVersesUthmaniTajweedResponse504,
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
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        QuranVersesUthmaniTajweedResponse200,
        QuranVersesUthmaniTajweedResponse400,
        QuranVersesUthmaniTajweedResponse401,
        QuranVersesUthmaniTajweedResponse403,
        QuranVersesUthmaniTajweedResponse404,
        QuranVersesUthmaniTajweedResponse422,
        QuranVersesUthmaniTajweedResponse429,
        QuranVersesUthmaniTajweedResponse500,
        QuranVersesUthmaniTajweedResponse502,
        QuranVersesUthmaniTajweedResponse503,
        QuranVersesUthmaniTajweedResponse504,
    ]
]:
    """Get Uthmani Tajweed Script of ayah

     Get Uthmani color coded tajweed text of ayah. Tajweed rules are embedded in text as `tajweed` html
    tags.

    Args:
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[QuranVersesUthmaniTajweedResponse200, QuranVersesUthmaniTajweedResponse400, QuranVersesUthmaniTajweedResponse401, QuranVersesUthmaniTajweedResponse403, QuranVersesUthmaniTajweedResponse404, QuranVersesUthmaniTajweedResponse422, QuranVersesUthmaniTajweedResponse429, QuranVersesUthmaniTajweedResponse500, QuranVersesUthmaniTajweedResponse502, QuranVersesUthmaniTajweedResponse503, QuranVersesUthmaniTajweedResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        QuranVersesUthmaniTajweedResponse200,
        QuranVersesUthmaniTajweedResponse400,
        QuranVersesUthmaniTajweedResponse401,
        QuranVersesUthmaniTajweedResponse403,
        QuranVersesUthmaniTajweedResponse404,
        QuranVersesUthmaniTajweedResponse422,
        QuranVersesUthmaniTajweedResponse429,
        QuranVersesUthmaniTajweedResponse500,
        QuranVersesUthmaniTajweedResponse502,
        QuranVersesUthmaniTajweedResponse503,
        QuranVersesUthmaniTajweedResponse504,
    ]
]:
    """Get Uthmani Tajweed Script of ayah

     Get Uthmani color coded tajweed text of ayah. Tajweed rules are embedded in text as `tajweed` html
    tags.

    Args:
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[QuranVersesUthmaniTajweedResponse200, QuranVersesUthmaniTajweedResponse400, QuranVersesUthmaniTajweedResponse401, QuranVersesUthmaniTajweedResponse403, QuranVersesUthmaniTajweedResponse404, QuranVersesUthmaniTajweedResponse422, QuranVersesUthmaniTajweedResponse429, QuranVersesUthmaniTajweedResponse500, QuranVersesUthmaniTajweedResponse502, QuranVersesUthmaniTajweedResponse503, QuranVersesUthmaniTajweedResponse504]
    """

    return sync_detailed(
        client=client,
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        QuranVersesUthmaniTajweedResponse200,
        QuranVersesUthmaniTajweedResponse400,
        QuranVersesUthmaniTajweedResponse401,
        QuranVersesUthmaniTajweedResponse403,
        QuranVersesUthmaniTajweedResponse404,
        QuranVersesUthmaniTajweedResponse422,
        QuranVersesUthmaniTajweedResponse429,
        QuranVersesUthmaniTajweedResponse500,
        QuranVersesUthmaniTajweedResponse502,
        QuranVersesUthmaniTajweedResponse503,
        QuranVersesUthmaniTajweedResponse504,
    ]
]:
    """Get Uthmani Tajweed Script of ayah

     Get Uthmani color coded tajweed text of ayah. Tajweed rules are embedded in text as `tajweed` html
    tags.

    Args:
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[QuranVersesUthmaniTajweedResponse200, QuranVersesUthmaniTajweedResponse400, QuranVersesUthmaniTajweedResponse401, QuranVersesUthmaniTajweedResponse403, QuranVersesUthmaniTajweedResponse404, QuranVersesUthmaniTajweedResponse422, QuranVersesUthmaniTajweedResponse429, QuranVersesUthmaniTajweedResponse500, QuranVersesUthmaniTajweedResponse502, QuranVersesUthmaniTajweedResponse503, QuranVersesUthmaniTajweedResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        QuranVersesUthmaniTajweedResponse200,
        QuranVersesUthmaniTajweedResponse400,
        QuranVersesUthmaniTajweedResponse401,
        QuranVersesUthmaniTajweedResponse403,
        QuranVersesUthmaniTajweedResponse404,
        QuranVersesUthmaniTajweedResponse422,
        QuranVersesUthmaniTajweedResponse429,
        QuranVersesUthmaniTajweedResponse500,
        QuranVersesUthmaniTajweedResponse502,
        QuranVersesUthmaniTajweedResponse503,
        QuranVersesUthmaniTajweedResponse504,
    ]
]:
    """Get Uthmani Tajweed Script of ayah

     Get Uthmani color coded tajweed text of ayah. Tajweed rules are embedded in text as `tajweed` html
    tags.

    Args:
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[QuranVersesUthmaniTajweedResponse200, QuranVersesUthmaniTajweedResponse400, QuranVersesUthmaniTajweedResponse401, QuranVersesUthmaniTajweedResponse403, QuranVersesUthmaniTajweedResponse404, QuranVersesUthmaniTajweedResponse422, QuranVersesUthmaniTajweedResponse429, QuranVersesUthmaniTajweedResponse500, QuranVersesUthmaniTajweedResponse502, QuranVersesUthmaniTajweedResponse503, QuranVersesUthmaniTajweedResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            chapter_number=chapter_number,
            juz_number=juz_number,
            page_number=page_number,
            hizb_number=hizb_number,
            rub_el_hizb_number=rub_el_hizb_number,
            verse_key=verse_key,
        )
    ).parsed
