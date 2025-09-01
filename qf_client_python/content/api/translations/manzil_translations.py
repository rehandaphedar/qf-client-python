from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.manzil_translations_response_200 import ManzilTranslationsResponse200
from ...models.manzil_translations_response_400 import ManzilTranslationsResponse400
from ...models.manzil_translations_response_401 import ManzilTranslationsResponse401
from ...models.manzil_translations_response_403 import ManzilTranslationsResponse403
from ...models.manzil_translations_response_404 import ManzilTranslationsResponse404
from ...models.manzil_translations_response_422 import ManzilTranslationsResponse422
from ...models.manzil_translations_response_429 import ManzilTranslationsResponse429
from ...models.manzil_translations_response_500 import ManzilTranslationsResponse500
from ...models.manzil_translations_response_502 import ManzilTranslationsResponse502
from ...models.manzil_translations_response_503 import ManzilTranslationsResponse503
from ...models.manzil_translations_response_504 import ManzilTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    manzil_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_manzil/{manzil_number}".format(
            resource_id=resource_id,
            manzil_number=manzil_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ManzilTranslationsResponse200,
        ManzilTranslationsResponse400,
        ManzilTranslationsResponse401,
        ManzilTranslationsResponse403,
        ManzilTranslationsResponse404,
        ManzilTranslationsResponse422,
        ManzilTranslationsResponse429,
        ManzilTranslationsResponse500,
        ManzilTranslationsResponse502,
        ManzilTranslationsResponse503,
        ManzilTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ManzilTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ManzilTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ManzilTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ManzilTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ManzilTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ManzilTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ManzilTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ManzilTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ManzilTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ManzilTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ManzilTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ManzilTranslationsResponse200,
        ManzilTranslationsResponse400,
        ManzilTranslationsResponse401,
        ManzilTranslationsResponse403,
        ManzilTranslationsResponse404,
        ManzilTranslationsResponse422,
        ManzilTranslationsResponse429,
        ManzilTranslationsResponse500,
        ManzilTranslationsResponse502,
        ManzilTranslationsResponse503,
        ManzilTranslationsResponse504,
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
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ManzilTranslationsResponse200,
        ManzilTranslationsResponse400,
        ManzilTranslationsResponse401,
        ManzilTranslationsResponse403,
        ManzilTranslationsResponse404,
        ManzilTranslationsResponse422,
        ManzilTranslationsResponse429,
        ManzilTranslationsResponse500,
        ManzilTranslationsResponse502,
        ManzilTranslationsResponse503,
        ManzilTranslationsResponse504,
    ]
]:
    """Get translations for specific Manzil

     Get list of translations for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ManzilTranslationsResponse200, ManzilTranslationsResponse400, ManzilTranslationsResponse401, ManzilTranslationsResponse403, ManzilTranslationsResponse404, ManzilTranslationsResponse422, ManzilTranslationsResponse429, ManzilTranslationsResponse500, ManzilTranslationsResponse502, ManzilTranslationsResponse503, ManzilTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        manzil_number=manzil_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ManzilTranslationsResponse200,
        ManzilTranslationsResponse400,
        ManzilTranslationsResponse401,
        ManzilTranslationsResponse403,
        ManzilTranslationsResponse404,
        ManzilTranslationsResponse422,
        ManzilTranslationsResponse429,
        ManzilTranslationsResponse500,
        ManzilTranslationsResponse502,
        ManzilTranslationsResponse503,
        ManzilTranslationsResponse504,
    ]
]:
    """Get translations for specific Manzil

     Get list of translations for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ManzilTranslationsResponse200, ManzilTranslationsResponse400, ManzilTranslationsResponse401, ManzilTranslationsResponse403, ManzilTranslationsResponse404, ManzilTranslationsResponse422, ManzilTranslationsResponse429, ManzilTranslationsResponse500, ManzilTranslationsResponse502, ManzilTranslationsResponse503, ManzilTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        manzil_number=manzil_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ManzilTranslationsResponse200,
        ManzilTranslationsResponse400,
        ManzilTranslationsResponse401,
        ManzilTranslationsResponse403,
        ManzilTranslationsResponse404,
        ManzilTranslationsResponse422,
        ManzilTranslationsResponse429,
        ManzilTranslationsResponse500,
        ManzilTranslationsResponse502,
        ManzilTranslationsResponse503,
        ManzilTranslationsResponse504,
    ]
]:
    """Get translations for specific Manzil

     Get list of translations for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ManzilTranslationsResponse200, ManzilTranslationsResponse400, ManzilTranslationsResponse401, ManzilTranslationsResponse403, ManzilTranslationsResponse404, ManzilTranslationsResponse422, ManzilTranslationsResponse429, ManzilTranslationsResponse500, ManzilTranslationsResponse502, ManzilTranslationsResponse503, ManzilTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        manzil_number=manzil_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ManzilTranslationsResponse200,
        ManzilTranslationsResponse400,
        ManzilTranslationsResponse401,
        ManzilTranslationsResponse403,
        ManzilTranslationsResponse404,
        ManzilTranslationsResponse422,
        ManzilTranslationsResponse429,
        ManzilTranslationsResponse500,
        ManzilTranslationsResponse502,
        ManzilTranslationsResponse503,
        ManzilTranslationsResponse504,
    ]
]:
    """Get translations for specific Manzil

     Get list of translations for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ManzilTranslationsResponse200, ManzilTranslationsResponse400, ManzilTranslationsResponse401, ManzilTranslationsResponse403, ManzilTranslationsResponse404, ManzilTranslationsResponse422, ManzilTranslationsResponse429, ManzilTranslationsResponse500, ManzilTranslationsResponse502, ManzilTranslationsResponse503, ManzilTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            manzil_number=manzil_number,
            client=client,
        )
    ).parsed
