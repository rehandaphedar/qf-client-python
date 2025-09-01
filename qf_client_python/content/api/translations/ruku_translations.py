from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ruku_translations_response_200 import RukuTranslationsResponse200
from ...models.ruku_translations_response_400 import RukuTranslationsResponse400
from ...models.ruku_translations_response_401 import RukuTranslationsResponse401
from ...models.ruku_translations_response_403 import RukuTranslationsResponse403
from ...models.ruku_translations_response_404 import RukuTranslationsResponse404
from ...models.ruku_translations_response_422 import RukuTranslationsResponse422
from ...models.ruku_translations_response_429 import RukuTranslationsResponse429
from ...models.ruku_translations_response_500 import RukuTranslationsResponse500
from ...models.ruku_translations_response_502 import RukuTranslationsResponse502
from ...models.ruku_translations_response_503 import RukuTranslationsResponse503
from ...models.ruku_translations_response_504 import RukuTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    ruku_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_ruku/{ruku_number}".format(
            resource_id=resource_id,
            ruku_number=ruku_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RukuTranslationsResponse200,
        RukuTranslationsResponse400,
        RukuTranslationsResponse401,
        RukuTranslationsResponse403,
        RukuTranslationsResponse404,
        RukuTranslationsResponse422,
        RukuTranslationsResponse429,
        RukuTranslationsResponse500,
        RukuTranslationsResponse502,
        RukuTranslationsResponse503,
        RukuTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RukuTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RukuTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RukuTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RukuTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RukuTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RukuTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RukuTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RukuTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RukuTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RukuTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RukuTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RukuTranslationsResponse200,
        RukuTranslationsResponse400,
        RukuTranslationsResponse401,
        RukuTranslationsResponse403,
        RukuTranslationsResponse404,
        RukuTranslationsResponse422,
        RukuTranslationsResponse429,
        RukuTranslationsResponse500,
        RukuTranslationsResponse502,
        RukuTranslationsResponse503,
        RukuTranslationsResponse504,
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
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RukuTranslationsResponse200,
        RukuTranslationsResponse400,
        RukuTranslationsResponse401,
        RukuTranslationsResponse403,
        RukuTranslationsResponse404,
        RukuTranslationsResponse422,
        RukuTranslationsResponse429,
        RukuTranslationsResponse500,
        RukuTranslationsResponse502,
        RukuTranslationsResponse503,
        RukuTranslationsResponse504,
    ]
]:
    """Get translations for specific Ruku

     Get list of translations for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RukuTranslationsResponse200, RukuTranslationsResponse400, RukuTranslationsResponse401, RukuTranslationsResponse403, RukuTranslationsResponse404, RukuTranslationsResponse422, RukuTranslationsResponse429, RukuTranslationsResponse500, RukuTranslationsResponse502, RukuTranslationsResponse503, RukuTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        ruku_number=ruku_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RukuTranslationsResponse200,
        RukuTranslationsResponse400,
        RukuTranslationsResponse401,
        RukuTranslationsResponse403,
        RukuTranslationsResponse404,
        RukuTranslationsResponse422,
        RukuTranslationsResponse429,
        RukuTranslationsResponse500,
        RukuTranslationsResponse502,
        RukuTranslationsResponse503,
        RukuTranslationsResponse504,
    ]
]:
    """Get translations for specific Ruku

     Get list of translations for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RukuTranslationsResponse200, RukuTranslationsResponse400, RukuTranslationsResponse401, RukuTranslationsResponse403, RukuTranslationsResponse404, RukuTranslationsResponse422, RukuTranslationsResponse429, RukuTranslationsResponse500, RukuTranslationsResponse502, RukuTranslationsResponse503, RukuTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        ruku_number=ruku_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RukuTranslationsResponse200,
        RukuTranslationsResponse400,
        RukuTranslationsResponse401,
        RukuTranslationsResponse403,
        RukuTranslationsResponse404,
        RukuTranslationsResponse422,
        RukuTranslationsResponse429,
        RukuTranslationsResponse500,
        RukuTranslationsResponse502,
        RukuTranslationsResponse503,
        RukuTranslationsResponse504,
    ]
]:
    """Get translations for specific Ruku

     Get list of translations for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RukuTranslationsResponse200, RukuTranslationsResponse400, RukuTranslationsResponse401, RukuTranslationsResponse403, RukuTranslationsResponse404, RukuTranslationsResponse422, RukuTranslationsResponse429, RukuTranslationsResponse500, RukuTranslationsResponse502, RukuTranslationsResponse503, RukuTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        ruku_number=ruku_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RukuTranslationsResponse200,
        RukuTranslationsResponse400,
        RukuTranslationsResponse401,
        RukuTranslationsResponse403,
        RukuTranslationsResponse404,
        RukuTranslationsResponse422,
        RukuTranslationsResponse429,
        RukuTranslationsResponse500,
        RukuTranslationsResponse502,
        RukuTranslationsResponse503,
        RukuTranslationsResponse504,
    ]
]:
    """Get translations for specific Ruku

     Get list of translations for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RukuTranslationsResponse200, RukuTranslationsResponse400, RukuTranslationsResponse401, RukuTranslationsResponse403, RukuTranslationsResponse404, RukuTranslationsResponse422, RukuTranslationsResponse429, RukuTranslationsResponse500, RukuTranslationsResponse502, RukuTranslationsResponse503, RukuTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            ruku_number=ruku_number,
            client=client,
        )
    ).parsed
