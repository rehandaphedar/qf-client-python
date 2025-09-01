from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rub_el_hizb_translations_response_200 import (
    RubElHizbTranslationsResponse200,
)
from ...models.rub_el_hizb_translations_response_400 import (
    RubElHizbTranslationsResponse400,
)
from ...models.rub_el_hizb_translations_response_401 import (
    RubElHizbTranslationsResponse401,
)
from ...models.rub_el_hizb_translations_response_403 import (
    RubElHizbTranslationsResponse403,
)
from ...models.rub_el_hizb_translations_response_404 import (
    RubElHizbTranslationsResponse404,
)
from ...models.rub_el_hizb_translations_response_422 import (
    RubElHizbTranslationsResponse422,
)
from ...models.rub_el_hizb_translations_response_429 import (
    RubElHizbTranslationsResponse429,
)
from ...models.rub_el_hizb_translations_response_500 import (
    RubElHizbTranslationsResponse500,
)
from ...models.rub_el_hizb_translations_response_502 import (
    RubElHizbTranslationsResponse502,
)
from ...models.rub_el_hizb_translations_response_503 import (
    RubElHizbTranslationsResponse503,
)
from ...models.rub_el_hizb_translations_response_504 import (
    RubElHizbTranslationsResponse504,
)
from ...types import Response


def _get_kwargs(
    resource_id: float,
    rub_el_hizb_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_rub_el_hizb/{rub_el_hizb_number}".format(
            resource_id=resource_id,
            rub_el_hizb_number=rub_el_hizb_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RubElHizbTranslationsResponse200,
        RubElHizbTranslationsResponse400,
        RubElHizbTranslationsResponse401,
        RubElHizbTranslationsResponse403,
        RubElHizbTranslationsResponse404,
        RubElHizbTranslationsResponse422,
        RubElHizbTranslationsResponse429,
        RubElHizbTranslationsResponse500,
        RubElHizbTranslationsResponse502,
        RubElHizbTranslationsResponse503,
        RubElHizbTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RubElHizbTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RubElHizbTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RubElHizbTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RubElHizbTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RubElHizbTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RubElHizbTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RubElHizbTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RubElHizbTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RubElHizbTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RubElHizbTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RubElHizbTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RubElHizbTranslationsResponse200,
        RubElHizbTranslationsResponse400,
        RubElHizbTranslationsResponse401,
        RubElHizbTranslationsResponse403,
        RubElHizbTranslationsResponse404,
        RubElHizbTranslationsResponse422,
        RubElHizbTranslationsResponse429,
        RubElHizbTranslationsResponse500,
        RubElHizbTranslationsResponse502,
        RubElHizbTranslationsResponse503,
        RubElHizbTranslationsResponse504,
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
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RubElHizbTranslationsResponse200,
        RubElHizbTranslationsResponse400,
        RubElHizbTranslationsResponse401,
        RubElHizbTranslationsResponse403,
        RubElHizbTranslationsResponse404,
        RubElHizbTranslationsResponse422,
        RubElHizbTranslationsResponse429,
        RubElHizbTranslationsResponse500,
        RubElHizbTranslationsResponse502,
        RubElHizbTranslationsResponse503,
        RubElHizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Rub el Hizb

     Get list of translations for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RubElHizbTranslationsResponse200, RubElHizbTranslationsResponse400, RubElHizbTranslationsResponse401, RubElHizbTranslationsResponse403, RubElHizbTranslationsResponse404, RubElHizbTranslationsResponse422, RubElHizbTranslationsResponse429, RubElHizbTranslationsResponse500, RubElHizbTranslationsResponse502, RubElHizbTranslationsResponse503, RubElHizbTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        rub_el_hizb_number=rub_el_hizb_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RubElHizbTranslationsResponse200,
        RubElHizbTranslationsResponse400,
        RubElHizbTranslationsResponse401,
        RubElHizbTranslationsResponse403,
        RubElHizbTranslationsResponse404,
        RubElHizbTranslationsResponse422,
        RubElHizbTranslationsResponse429,
        RubElHizbTranslationsResponse500,
        RubElHizbTranslationsResponse502,
        RubElHizbTranslationsResponse503,
        RubElHizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Rub el Hizb

     Get list of translations for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RubElHizbTranslationsResponse200, RubElHizbTranslationsResponse400, RubElHizbTranslationsResponse401, RubElHizbTranslationsResponse403, RubElHizbTranslationsResponse404, RubElHizbTranslationsResponse422, RubElHizbTranslationsResponse429, RubElHizbTranslationsResponse500, RubElHizbTranslationsResponse502, RubElHizbTranslationsResponse503, RubElHizbTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        rub_el_hizb_number=rub_el_hizb_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RubElHizbTranslationsResponse200,
        RubElHizbTranslationsResponse400,
        RubElHizbTranslationsResponse401,
        RubElHizbTranslationsResponse403,
        RubElHizbTranslationsResponse404,
        RubElHizbTranslationsResponse422,
        RubElHizbTranslationsResponse429,
        RubElHizbTranslationsResponse500,
        RubElHizbTranslationsResponse502,
        RubElHizbTranslationsResponse503,
        RubElHizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Rub el Hizb

     Get list of translations for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RubElHizbTranslationsResponse200, RubElHizbTranslationsResponse400, RubElHizbTranslationsResponse401, RubElHizbTranslationsResponse403, RubElHizbTranslationsResponse404, RubElHizbTranslationsResponse422, RubElHizbTranslationsResponse429, RubElHizbTranslationsResponse500, RubElHizbTranslationsResponse502, RubElHizbTranslationsResponse503, RubElHizbTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        rub_el_hizb_number=rub_el_hizb_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RubElHizbTranslationsResponse200,
        RubElHizbTranslationsResponse400,
        RubElHizbTranslationsResponse401,
        RubElHizbTranslationsResponse403,
        RubElHizbTranslationsResponse404,
        RubElHizbTranslationsResponse422,
        RubElHizbTranslationsResponse429,
        RubElHizbTranslationsResponse500,
        RubElHizbTranslationsResponse502,
        RubElHizbTranslationsResponse503,
        RubElHizbTranslationsResponse504,
    ]
]:
    """Get translations for specific Rub el Hizb

     Get list of translations for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RubElHizbTranslationsResponse200, RubElHizbTranslationsResponse400, RubElHizbTranslationsResponse401, RubElHizbTranslationsResponse403, RubElHizbTranslationsResponse404, RubElHizbTranslationsResponse422, RubElHizbTranslationsResponse429, RubElHizbTranslationsResponse500, RubElHizbTranslationsResponse502, RubElHizbTranslationsResponse503, RubElHizbTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            rub_el_hizb_number=rub_el_hizb_number,
            client=client,
        )
    ).parsed
