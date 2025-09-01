from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.hizb_translations_response_200 import HizbTranslationsResponse200
from ...models.hizb_translations_response_400 import HizbTranslationsResponse400
from ...models.hizb_translations_response_401 import HizbTranslationsResponse401
from ...models.hizb_translations_response_403 import HizbTranslationsResponse403
from ...models.hizb_translations_response_404 import HizbTranslationsResponse404
from ...models.hizb_translations_response_422 import HizbTranslationsResponse422
from ...models.hizb_translations_response_429 import HizbTranslationsResponse429
from ...models.hizb_translations_response_500 import HizbTranslationsResponse500
from ...models.hizb_translations_response_502 import HizbTranslationsResponse502
from ...models.hizb_translations_response_503 import HizbTranslationsResponse503
from ...models.hizb_translations_response_504 import HizbTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    hizb_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_hizb/{hizb_number}".format(
            resource_id=resource_id,
            hizb_number=hizb_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        HizbTranslationsResponse200,
        HizbTranslationsResponse400,
        HizbTranslationsResponse401,
        HizbTranslationsResponse403,
        HizbTranslationsResponse404,
        HizbTranslationsResponse422,
        HizbTranslationsResponse429,
        HizbTranslationsResponse500,
        HizbTranslationsResponse502,
        HizbTranslationsResponse503,
        HizbTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = HizbTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = HizbTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = HizbTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HizbTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = HizbTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = HizbTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = HizbTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = HizbTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = HizbTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = HizbTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = HizbTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        HizbTranslationsResponse200,
        HizbTranslationsResponse400,
        HizbTranslationsResponse401,
        HizbTranslationsResponse403,
        HizbTranslationsResponse404,
        HizbTranslationsResponse422,
        HizbTranslationsResponse429,
        HizbTranslationsResponse500,
        HizbTranslationsResponse502,
        HizbTranslationsResponse503,
        HizbTranslationsResponse504,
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
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        HizbTranslationsResponse200,
        HizbTranslationsResponse400,
        HizbTranslationsResponse401,
        HizbTranslationsResponse403,
        HizbTranslationsResponse404,
        HizbTranslationsResponse422,
        HizbTranslationsResponse429,
        HizbTranslationsResponse500,
        HizbTranslationsResponse502,
        HizbTranslationsResponse503,
        HizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Hizb

     Get list of translations for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[HizbTranslationsResponse200, HizbTranslationsResponse400, HizbTranslationsResponse401, HizbTranslationsResponse403, HizbTranslationsResponse404, HizbTranslationsResponse422, HizbTranslationsResponse429, HizbTranslationsResponse500, HizbTranslationsResponse502, HizbTranslationsResponse503, HizbTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        hizb_number=hizb_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        HizbTranslationsResponse200,
        HizbTranslationsResponse400,
        HizbTranslationsResponse401,
        HizbTranslationsResponse403,
        HizbTranslationsResponse404,
        HizbTranslationsResponse422,
        HizbTranslationsResponse429,
        HizbTranslationsResponse500,
        HizbTranslationsResponse502,
        HizbTranslationsResponse503,
        HizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Hizb

     Get list of translations for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[HizbTranslationsResponse200, HizbTranslationsResponse400, HizbTranslationsResponse401, HizbTranslationsResponse403, HizbTranslationsResponse404, HizbTranslationsResponse422, HizbTranslationsResponse429, HizbTranslationsResponse500, HizbTranslationsResponse502, HizbTranslationsResponse503, HizbTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        hizb_number=hizb_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        HizbTranslationsResponse200,
        HizbTranslationsResponse400,
        HizbTranslationsResponse401,
        HizbTranslationsResponse403,
        HizbTranslationsResponse404,
        HizbTranslationsResponse422,
        HizbTranslationsResponse429,
        HizbTranslationsResponse500,
        HizbTranslationsResponse502,
        HizbTranslationsResponse503,
        HizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Hizb

     Get list of translations for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[HizbTranslationsResponse200, HizbTranslationsResponse400, HizbTranslationsResponse401, HizbTranslationsResponse403, HizbTranslationsResponse404, HizbTranslationsResponse422, HizbTranslationsResponse429, HizbTranslationsResponse500, HizbTranslationsResponse502, HizbTranslationsResponse503, HizbTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        hizb_number=hizb_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        HizbTranslationsResponse200,
        HizbTranslationsResponse400,
        HizbTranslationsResponse401,
        HizbTranslationsResponse403,
        HizbTranslationsResponse404,
        HizbTranslationsResponse422,
        HizbTranslationsResponse429,
        HizbTranslationsResponse500,
        HizbTranslationsResponse502,
        HizbTranslationsResponse503,
        HizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Hizb

     Get list of translations for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[HizbTranslationsResponse200, HizbTranslationsResponse400, HizbTranslationsResponse401, HizbTranslationsResponse403, HizbTranslationsResponse404, HizbTranslationsResponse422, HizbTranslationsResponse429, HizbTranslationsResponse500, HizbTranslationsResponse502, HizbTranslationsResponse503, HizbTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            hizb_number=hizb_number,
            client=client,
        )
    ).parsed
