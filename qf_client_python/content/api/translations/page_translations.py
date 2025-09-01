from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_translations_response_200 import PageTranslationsResponse200
from ...models.page_translations_response_400 import PageTranslationsResponse400
from ...models.page_translations_response_401 import PageTranslationsResponse401
from ...models.page_translations_response_403 import PageTranslationsResponse403
from ...models.page_translations_response_404 import PageTranslationsResponse404
from ...models.page_translations_response_422 import PageTranslationsResponse422
from ...models.page_translations_response_429 import PageTranslationsResponse429
from ...models.page_translations_response_500 import PageTranslationsResponse500
from ...models.page_translations_response_502 import PageTranslationsResponse502
from ...models.page_translations_response_503 import PageTranslationsResponse503
from ...models.page_translations_response_504 import PageTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    page_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_page/{page_number}".format(
            resource_id=resource_id,
            page_number=page_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PageTranslationsResponse200,
        PageTranslationsResponse400,
        PageTranslationsResponse401,
        PageTranslationsResponse403,
        PageTranslationsResponse404,
        PageTranslationsResponse422,
        PageTranslationsResponse429,
        PageTranslationsResponse500,
        PageTranslationsResponse502,
        PageTranslationsResponse503,
        PageTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PageTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PageTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PageTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PageTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PageTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PageTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PageTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PageTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PageTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PageTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PageTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PageTranslationsResponse200,
        PageTranslationsResponse400,
        PageTranslationsResponse401,
        PageTranslationsResponse403,
        PageTranslationsResponse404,
        PageTranslationsResponse422,
        PageTranslationsResponse429,
        PageTranslationsResponse500,
        PageTranslationsResponse502,
        PageTranslationsResponse503,
        PageTranslationsResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    resource_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        PageTranslationsResponse200,
        PageTranslationsResponse400,
        PageTranslationsResponse401,
        PageTranslationsResponse403,
        PageTranslationsResponse404,
        PageTranslationsResponse422,
        PageTranslationsResponse429,
        PageTranslationsResponse500,
        PageTranslationsResponse502,
        PageTranslationsResponse503,
        PageTranslationsResponse504,
    ]
]:
    """Get translations for specific Madani Mushaf page

     Get list of translations for a specific Madani Mushaf page.

    Args:
        resource_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PageTranslationsResponse200, PageTranslationsResponse400, PageTranslationsResponse401, PageTranslationsResponse403, PageTranslationsResponse404, PageTranslationsResponse422, PageTranslationsResponse429, PageTranslationsResponse500, PageTranslationsResponse502, PageTranslationsResponse503, PageTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        page_number=page_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        PageTranslationsResponse200,
        PageTranslationsResponse400,
        PageTranslationsResponse401,
        PageTranslationsResponse403,
        PageTranslationsResponse404,
        PageTranslationsResponse422,
        PageTranslationsResponse429,
        PageTranslationsResponse500,
        PageTranslationsResponse502,
        PageTranslationsResponse503,
        PageTranslationsResponse504,
    ]
]:
    """Get translations for specific Madani Mushaf page

     Get list of translations for a specific Madani Mushaf page.

    Args:
        resource_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PageTranslationsResponse200, PageTranslationsResponse400, PageTranslationsResponse401, PageTranslationsResponse403, PageTranslationsResponse404, PageTranslationsResponse422, PageTranslationsResponse429, PageTranslationsResponse500, PageTranslationsResponse502, PageTranslationsResponse503, PageTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        page_number=page_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        PageTranslationsResponse200,
        PageTranslationsResponse400,
        PageTranslationsResponse401,
        PageTranslationsResponse403,
        PageTranslationsResponse404,
        PageTranslationsResponse422,
        PageTranslationsResponse429,
        PageTranslationsResponse500,
        PageTranslationsResponse502,
        PageTranslationsResponse503,
        PageTranslationsResponse504,
    ]
]:
    """Get translations for specific Madani Mushaf page

     Get list of translations for a specific Madani Mushaf page.

    Args:
        resource_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PageTranslationsResponse200, PageTranslationsResponse400, PageTranslationsResponse401, PageTranslationsResponse403, PageTranslationsResponse404, PageTranslationsResponse422, PageTranslationsResponse429, PageTranslationsResponse500, PageTranslationsResponse502, PageTranslationsResponse503, PageTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        page_number=page_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        PageTranslationsResponse200,
        PageTranslationsResponse400,
        PageTranslationsResponse401,
        PageTranslationsResponse403,
        PageTranslationsResponse404,
        PageTranslationsResponse422,
        PageTranslationsResponse429,
        PageTranslationsResponse500,
        PageTranslationsResponse502,
        PageTranslationsResponse503,
        PageTranslationsResponse504,
    ]
]:
    """Get translations for specific Madani Mushaf page

     Get list of translations for a specific Madani Mushaf page.

    Args:
        resource_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PageTranslationsResponse200, PageTranslationsResponse400, PageTranslationsResponse401, PageTranslationsResponse403, PageTranslationsResponse404, PageTranslationsResponse422, PageTranslationsResponse429, PageTranslationsResponse500, PageTranslationsResponse502, PageTranslationsResponse503, PageTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            page_number=page_number,
            client=client,
        )
    ).parsed
