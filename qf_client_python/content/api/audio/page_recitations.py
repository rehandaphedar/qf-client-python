from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_recitations_response_200 import PageRecitationsResponse200
from ...models.page_recitations_response_400 import PageRecitationsResponse400
from ...models.page_recitations_response_401 import PageRecitationsResponse401
from ...models.page_recitations_response_403 import PageRecitationsResponse403
from ...models.page_recitations_response_404 import PageRecitationsResponse404
from ...models.page_recitations_response_422 import PageRecitationsResponse422
from ...models.page_recitations_response_429 import PageRecitationsResponse429
from ...models.page_recitations_response_500 import PageRecitationsResponse500
from ...models.page_recitations_response_502 import PageRecitationsResponse502
from ...models.page_recitations_response_503 import PageRecitationsResponse503
from ...models.page_recitations_response_504 import PageRecitationsResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    page_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_page/{page_number}".format(
            recitation_id=recitation_id,
            page_number=page_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PageRecitationsResponse200,
        PageRecitationsResponse400,
        PageRecitationsResponse401,
        PageRecitationsResponse403,
        PageRecitationsResponse404,
        PageRecitationsResponse422,
        PageRecitationsResponse429,
        PageRecitationsResponse500,
        PageRecitationsResponse502,
        PageRecitationsResponse503,
        PageRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PageRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PageRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PageRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PageRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PageRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PageRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PageRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PageRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PageRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PageRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PageRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PageRecitationsResponse200,
        PageRecitationsResponse400,
        PageRecitationsResponse401,
        PageRecitationsResponse403,
        PageRecitationsResponse404,
        PageRecitationsResponse422,
        PageRecitationsResponse429,
        PageRecitationsResponse500,
        PageRecitationsResponse502,
        PageRecitationsResponse503,
        PageRecitationsResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    recitation_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        PageRecitationsResponse200,
        PageRecitationsResponse400,
        PageRecitationsResponse401,
        PageRecitationsResponse403,
        PageRecitationsResponse404,
        PageRecitationsResponse422,
        PageRecitationsResponse429,
        PageRecitationsResponse500,
        PageRecitationsResponse502,
        PageRecitationsResponse503,
        PageRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Madani Mushaf page

     Get list of ayah AudioFile for a Madani Mushaf page.

    Args:
        recitation_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PageRecitationsResponse200, PageRecitationsResponse400, PageRecitationsResponse401, PageRecitationsResponse403, PageRecitationsResponse404, PageRecitationsResponse422, PageRecitationsResponse429, PageRecitationsResponse500, PageRecitationsResponse502, PageRecitationsResponse503, PageRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        page_number=page_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        PageRecitationsResponse200,
        PageRecitationsResponse400,
        PageRecitationsResponse401,
        PageRecitationsResponse403,
        PageRecitationsResponse404,
        PageRecitationsResponse422,
        PageRecitationsResponse429,
        PageRecitationsResponse500,
        PageRecitationsResponse502,
        PageRecitationsResponse503,
        PageRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Madani Mushaf page

     Get list of ayah AudioFile for a Madani Mushaf page.

    Args:
        recitation_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PageRecitationsResponse200, PageRecitationsResponse400, PageRecitationsResponse401, PageRecitationsResponse403, PageRecitationsResponse404, PageRecitationsResponse422, PageRecitationsResponse429, PageRecitationsResponse500, PageRecitationsResponse502, PageRecitationsResponse503, PageRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        page_number=page_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        PageRecitationsResponse200,
        PageRecitationsResponse400,
        PageRecitationsResponse401,
        PageRecitationsResponse403,
        PageRecitationsResponse404,
        PageRecitationsResponse422,
        PageRecitationsResponse429,
        PageRecitationsResponse500,
        PageRecitationsResponse502,
        PageRecitationsResponse503,
        PageRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Madani Mushaf page

     Get list of ayah AudioFile for a Madani Mushaf page.

    Args:
        recitation_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PageRecitationsResponse200, PageRecitationsResponse400, PageRecitationsResponse401, PageRecitationsResponse403, PageRecitationsResponse404, PageRecitationsResponse422, PageRecitationsResponse429, PageRecitationsResponse500, PageRecitationsResponse502, PageRecitationsResponse503, PageRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        page_number=page_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    page_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        PageRecitationsResponse200,
        PageRecitationsResponse400,
        PageRecitationsResponse401,
        PageRecitationsResponse403,
        PageRecitationsResponse404,
        PageRecitationsResponse422,
        PageRecitationsResponse429,
        PageRecitationsResponse500,
        PageRecitationsResponse502,
        PageRecitationsResponse503,
        PageRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Madani Mushaf page

     Get list of ayah AudioFile for a Madani Mushaf page.

    Args:
        recitation_id (float):
        page_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PageRecitationsResponse200, PageRecitationsResponse400, PageRecitationsResponse401, PageRecitationsResponse403, PageRecitationsResponse404, PageRecitationsResponse422, PageRecitationsResponse429, PageRecitationsResponse500, PageRecitationsResponse502, PageRecitationsResponse503, PageRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            page_number=page_number,
            client=client,
        )
    ).parsed
