from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quran_verses_indopak_response_200 import QuranVersesIndopakResponse200
from ...models.quran_verses_indopak_response_400 import QuranVersesIndopakResponse400
from ...models.quran_verses_indopak_response_401 import QuranVersesIndopakResponse401
from ...models.quran_verses_indopak_response_403 import QuranVersesIndopakResponse403
from ...models.quran_verses_indopak_response_404 import QuranVersesIndopakResponse404
from ...models.quran_verses_indopak_response_422 import QuranVersesIndopakResponse422
from ...models.quran_verses_indopak_response_429 import QuranVersesIndopakResponse429
from ...models.quran_verses_indopak_response_500 import QuranVersesIndopakResponse500
from ...models.quran_verses_indopak_response_502 import QuranVersesIndopakResponse502
from ...models.quran_verses_indopak_response_503 import QuranVersesIndopakResponse503
from ...models.quran_verses_indopak_response_504 import QuranVersesIndopakResponse504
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
        "url": "/quran/verses/indopak",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        QuranVersesIndopakResponse200,
        QuranVersesIndopakResponse400,
        QuranVersesIndopakResponse401,
        QuranVersesIndopakResponse403,
        QuranVersesIndopakResponse404,
        QuranVersesIndopakResponse422,
        QuranVersesIndopakResponse429,
        QuranVersesIndopakResponse500,
        QuranVersesIndopakResponse502,
        QuranVersesIndopakResponse503,
        QuranVersesIndopakResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = QuranVersesIndopakResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = QuranVersesIndopakResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = QuranVersesIndopakResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = QuranVersesIndopakResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = QuranVersesIndopakResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = QuranVersesIndopakResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = QuranVersesIndopakResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = QuranVersesIndopakResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = QuranVersesIndopakResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = QuranVersesIndopakResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = QuranVersesIndopakResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        QuranVersesIndopakResponse200,
        QuranVersesIndopakResponse400,
        QuranVersesIndopakResponse401,
        QuranVersesIndopakResponse403,
        QuranVersesIndopakResponse404,
        QuranVersesIndopakResponse422,
        QuranVersesIndopakResponse429,
        QuranVersesIndopakResponse500,
        QuranVersesIndopakResponse502,
        QuranVersesIndopakResponse503,
        QuranVersesIndopakResponse504,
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
        QuranVersesIndopakResponse200,
        QuranVersesIndopakResponse400,
        QuranVersesIndopakResponse401,
        QuranVersesIndopakResponse403,
        QuranVersesIndopakResponse404,
        QuranVersesIndopakResponse422,
        QuranVersesIndopakResponse429,
        QuranVersesIndopakResponse500,
        QuranVersesIndopakResponse502,
        QuranVersesIndopakResponse503,
        QuranVersesIndopakResponse504,
    ]
]:
    """Get Indopak Script of ayah

     Get Indopak script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Indopak script of whole Quran.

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
        Response[Union[QuranVersesIndopakResponse200, QuranVersesIndopakResponse400, QuranVersesIndopakResponse401, QuranVersesIndopakResponse403, QuranVersesIndopakResponse404, QuranVersesIndopakResponse422, QuranVersesIndopakResponse429, QuranVersesIndopakResponse500, QuranVersesIndopakResponse502, QuranVersesIndopakResponse503, QuranVersesIndopakResponse504]]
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
        QuranVersesIndopakResponse200,
        QuranVersesIndopakResponse400,
        QuranVersesIndopakResponse401,
        QuranVersesIndopakResponse403,
        QuranVersesIndopakResponse404,
        QuranVersesIndopakResponse422,
        QuranVersesIndopakResponse429,
        QuranVersesIndopakResponse500,
        QuranVersesIndopakResponse502,
        QuranVersesIndopakResponse503,
        QuranVersesIndopakResponse504,
    ]
]:
    """Get Indopak Script of ayah

     Get Indopak script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Indopak script of whole Quran.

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
        Union[QuranVersesIndopakResponse200, QuranVersesIndopakResponse400, QuranVersesIndopakResponse401, QuranVersesIndopakResponse403, QuranVersesIndopakResponse404, QuranVersesIndopakResponse422, QuranVersesIndopakResponse429, QuranVersesIndopakResponse500, QuranVersesIndopakResponse502, QuranVersesIndopakResponse503, QuranVersesIndopakResponse504]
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
        QuranVersesIndopakResponse200,
        QuranVersesIndopakResponse400,
        QuranVersesIndopakResponse401,
        QuranVersesIndopakResponse403,
        QuranVersesIndopakResponse404,
        QuranVersesIndopakResponse422,
        QuranVersesIndopakResponse429,
        QuranVersesIndopakResponse500,
        QuranVersesIndopakResponse502,
        QuranVersesIndopakResponse503,
        QuranVersesIndopakResponse504,
    ]
]:
    """Get Indopak Script of ayah

     Get Indopak script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Indopak script of whole Quran.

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
        Response[Union[QuranVersesIndopakResponse200, QuranVersesIndopakResponse400, QuranVersesIndopakResponse401, QuranVersesIndopakResponse403, QuranVersesIndopakResponse404, QuranVersesIndopakResponse422, QuranVersesIndopakResponse429, QuranVersesIndopakResponse500, QuranVersesIndopakResponse502, QuranVersesIndopakResponse503, QuranVersesIndopakResponse504]]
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
        QuranVersesIndopakResponse200,
        QuranVersesIndopakResponse400,
        QuranVersesIndopakResponse401,
        QuranVersesIndopakResponse403,
        QuranVersesIndopakResponse404,
        QuranVersesIndopakResponse422,
        QuranVersesIndopakResponse429,
        QuranVersesIndopakResponse500,
        QuranVersesIndopakResponse502,
        QuranVersesIndopakResponse503,
        QuranVersesIndopakResponse504,
    ]
]:
    """Get Indopak Script of ayah

     Get Indopak script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Indopak script of whole Quran.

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
        Union[QuranVersesIndopakResponse200, QuranVersesIndopakResponse400, QuranVersesIndopakResponse401, QuranVersesIndopakResponse403, QuranVersesIndopakResponse404, QuranVersesIndopakResponse422, QuranVersesIndopakResponse429, QuranVersesIndopakResponse500, QuranVersesIndopakResponse502, QuranVersesIndopakResponse503, QuranVersesIndopakResponse504]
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
