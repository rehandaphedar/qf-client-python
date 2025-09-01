from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tafsir_response_200 import TafsirResponse200
from ...models.tafsir_response_400 import TafsirResponse400
from ...models.tafsir_response_401 import TafsirResponse401
from ...models.tafsir_response_403 import TafsirResponse403
from ...models.tafsir_response_404 import TafsirResponse404
from ...models.tafsir_response_422 import TafsirResponse422
from ...models.tafsir_response_429 import TafsirResponse429
from ...models.tafsir_response_500 import TafsirResponse500
from ...models.tafsir_response_502 import TafsirResponse502
from ...models.tafsir_response_503 import TafsirResponse503
from ...models.tafsir_response_504 import TafsirResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tafsir_id: float,
    *,
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["fields"] = fields

    params["chapter_number"] = chapter_number

    params["juz_number"] = juz_number

    params["page_number"] = page_number

    params["hizb_number"] = hizb_number

    params["rub_el_hizb_number"] = rub_el_hizb_number

    params["verse_key"] = verse_key

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quran/tafsirs/{tafsir_id}".format(
            tafsir_id=tafsir_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        TafsirResponse200,
        TafsirResponse400,
        TafsirResponse401,
        TafsirResponse403,
        TafsirResponse404,
        TafsirResponse422,
        TafsirResponse429,
        TafsirResponse500,
        TafsirResponse502,
        TafsirResponse503,
        TafsirResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = TafsirResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TafsirResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TafsirResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = TafsirResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TafsirResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TafsirResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TafsirResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TafsirResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = TafsirResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = TafsirResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = TafsirResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        TafsirResponse200,
        TafsirResponse400,
        TafsirResponse401,
        TafsirResponse403,
        TafsirResponse404,
        TafsirResponse422,
        TafsirResponse429,
        TafsirResponse500,
        TafsirResponse502,
        TafsirResponse503,
        TafsirResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tafsir_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        TafsirResponse200,
        TafsirResponse400,
        TafsirResponse401,
        TafsirResponse403,
        TafsirResponse404,
        TafsirResponse422,
        TafsirResponse429,
        TafsirResponse500,
        TafsirResponse502,
        TafsirResponse503,
        TafsirResponse504,
    ]
]:
    """Get a single tafsir

     Get a single Tafsir of all ayah.

    See [/resources/tafsirs](/docs/content_apis_versioned/tafsirs) endpoint to fetch available tafsirs.

    You can also include more fields of tafsir using `fields` query string.

    Args:
        tafsir_id (float):
        fields (Union[Unset, str]):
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
        Response[Union[TafsirResponse200, TafsirResponse400, TafsirResponse401, TafsirResponse403, TafsirResponse404, TafsirResponse422, TafsirResponse429, TafsirResponse500, TafsirResponse502, TafsirResponse503, TafsirResponse504]]
    """

    kwargs = _get_kwargs(
        tafsir_id=tafsir_id,
        fields=fields,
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
    tafsir_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        TafsirResponse200,
        TafsirResponse400,
        TafsirResponse401,
        TafsirResponse403,
        TafsirResponse404,
        TafsirResponse422,
        TafsirResponse429,
        TafsirResponse500,
        TafsirResponse502,
        TafsirResponse503,
        TafsirResponse504,
    ]
]:
    """Get a single tafsir

     Get a single Tafsir of all ayah.

    See [/resources/tafsirs](/docs/content_apis_versioned/tafsirs) endpoint to fetch available tafsirs.

    You can also include more fields of tafsir using `fields` query string.

    Args:
        tafsir_id (float):
        fields (Union[Unset, str]):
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
        Union[TafsirResponse200, TafsirResponse400, TafsirResponse401, TafsirResponse403, TafsirResponse404, TafsirResponse422, TafsirResponse429, TafsirResponse500, TafsirResponse502, TafsirResponse503, TafsirResponse504]
    """

    return sync_detailed(
        tafsir_id=tafsir_id,
        client=client,
        fields=fields,
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    ).parsed


async def asyncio_detailed(
    tafsir_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        TafsirResponse200,
        TafsirResponse400,
        TafsirResponse401,
        TafsirResponse403,
        TafsirResponse404,
        TafsirResponse422,
        TafsirResponse429,
        TafsirResponse500,
        TafsirResponse502,
        TafsirResponse503,
        TafsirResponse504,
    ]
]:
    """Get a single tafsir

     Get a single Tafsir of all ayah.

    See [/resources/tafsirs](/docs/content_apis_versioned/tafsirs) endpoint to fetch available tafsirs.

    You can also include more fields of tafsir using `fields` query string.

    Args:
        tafsir_id (float):
        fields (Union[Unset, str]):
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
        Response[Union[TafsirResponse200, TafsirResponse400, TafsirResponse401, TafsirResponse403, TafsirResponse404, TafsirResponse422, TafsirResponse429, TafsirResponse500, TafsirResponse502, TafsirResponse503, TafsirResponse504]]
    """

    kwargs = _get_kwargs(
        tafsir_id=tafsir_id,
        fields=fields,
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
    tafsir_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        TafsirResponse200,
        TafsirResponse400,
        TafsirResponse401,
        TafsirResponse403,
        TafsirResponse404,
        TafsirResponse422,
        TafsirResponse429,
        TafsirResponse500,
        TafsirResponse502,
        TafsirResponse503,
        TafsirResponse504,
    ]
]:
    """Get a single tafsir

     Get a single Tafsir of all ayah.

    See [/resources/tafsirs](/docs/content_apis_versioned/tafsirs) endpoint to fetch available tafsirs.

    You can also include more fields of tafsir using `fields` query string.

    Args:
        tafsir_id (float):
        fields (Union[Unset, str]):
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
        Union[TafsirResponse200, TafsirResponse400, TafsirResponse401, TafsirResponse403, TafsirResponse404, TafsirResponse422, TafsirResponse429, TafsirResponse500, TafsirResponse502, TafsirResponse503, TafsirResponse504]
    """

    return (
        await asyncio_detailed(
            tafsir_id=tafsir_id,
            client=client,
            fields=fields,
            chapter_number=chapter_number,
            juz_number=juz_number,
            page_number=page_number,
            hizb_number=hizb_number,
            rub_el_hizb_number=rub_el_hizb_number,
            verse_key=verse_key,
        )
    ).parsed
