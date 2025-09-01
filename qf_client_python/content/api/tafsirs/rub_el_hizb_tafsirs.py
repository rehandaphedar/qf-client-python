from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rub_el_hizb_tafsirs_response_200 import RubElHizbTafsirsResponse200
from ...models.rub_el_hizb_tafsirs_response_400 import RubElHizbTafsirsResponse400
from ...models.rub_el_hizb_tafsirs_response_401 import RubElHizbTafsirsResponse401
from ...models.rub_el_hizb_tafsirs_response_403 import RubElHizbTafsirsResponse403
from ...models.rub_el_hizb_tafsirs_response_404 import RubElHizbTafsirsResponse404
from ...models.rub_el_hizb_tafsirs_response_422 import RubElHizbTafsirsResponse422
from ...models.rub_el_hizb_tafsirs_response_429 import RubElHizbTafsirsResponse429
from ...models.rub_el_hizb_tafsirs_response_500 import RubElHizbTafsirsResponse500
from ...models.rub_el_hizb_tafsirs_response_502 import RubElHizbTafsirsResponse502
from ...models.rub_el_hizb_tafsirs_response_503 import RubElHizbTafsirsResponse503
from ...models.rub_el_hizb_tafsirs_response_504 import RubElHizbTafsirsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    rub_el_hizb_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tafsirs/{resource_id}/by_rub_el_hizb/{rub_el_hizb_number}".format(
            resource_id=resource_id,
            rub_el_hizb_number=rub_el_hizb_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RubElHizbTafsirsResponse200,
        RubElHizbTafsirsResponse400,
        RubElHizbTafsirsResponse401,
        RubElHizbTafsirsResponse403,
        RubElHizbTafsirsResponse404,
        RubElHizbTafsirsResponse422,
        RubElHizbTafsirsResponse429,
        RubElHizbTafsirsResponse500,
        RubElHizbTafsirsResponse502,
        RubElHizbTafsirsResponse503,
        RubElHizbTafsirsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RubElHizbTafsirsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RubElHizbTafsirsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RubElHizbTafsirsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RubElHizbTafsirsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RubElHizbTafsirsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RubElHizbTafsirsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RubElHizbTafsirsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RubElHizbTafsirsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RubElHizbTafsirsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RubElHizbTafsirsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RubElHizbTafsirsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RubElHizbTafsirsResponse200,
        RubElHizbTafsirsResponse400,
        RubElHizbTafsirsResponse401,
        RubElHizbTafsirsResponse403,
        RubElHizbTafsirsResponse404,
        RubElHizbTafsirsResponse422,
        RubElHizbTafsirsResponse429,
        RubElHizbTafsirsResponse500,
        RubElHizbTafsirsResponse502,
        RubElHizbTafsirsResponse503,
        RubElHizbTafsirsResponse504,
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
        RubElHizbTafsirsResponse200,
        RubElHizbTafsirsResponse400,
        RubElHizbTafsirsResponse401,
        RubElHizbTafsirsResponse403,
        RubElHizbTafsirsResponse404,
        RubElHizbTafsirsResponse422,
        RubElHizbTafsirsResponse429,
        RubElHizbTafsirsResponse500,
        RubElHizbTafsirsResponse502,
        RubElHizbTafsirsResponse503,
        RubElHizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Rub el Hizb

     Get list of tafsirs for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RubElHizbTafsirsResponse200, RubElHizbTafsirsResponse400, RubElHizbTafsirsResponse401, RubElHizbTafsirsResponse403, RubElHizbTafsirsResponse404, RubElHizbTafsirsResponse422, RubElHizbTafsirsResponse429, RubElHizbTafsirsResponse500, RubElHizbTafsirsResponse502, RubElHizbTafsirsResponse503, RubElHizbTafsirsResponse504]]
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
        RubElHizbTafsirsResponse200,
        RubElHizbTafsirsResponse400,
        RubElHizbTafsirsResponse401,
        RubElHizbTafsirsResponse403,
        RubElHizbTafsirsResponse404,
        RubElHizbTafsirsResponse422,
        RubElHizbTafsirsResponse429,
        RubElHizbTafsirsResponse500,
        RubElHizbTafsirsResponse502,
        RubElHizbTafsirsResponse503,
        RubElHizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Rub el Hizb

     Get list of tafsirs for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RubElHizbTafsirsResponse200, RubElHizbTafsirsResponse400, RubElHizbTafsirsResponse401, RubElHizbTafsirsResponse403, RubElHizbTafsirsResponse404, RubElHizbTafsirsResponse422, RubElHizbTafsirsResponse429, RubElHizbTafsirsResponse500, RubElHizbTafsirsResponse502, RubElHizbTafsirsResponse503, RubElHizbTafsirsResponse504]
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
        RubElHizbTafsirsResponse200,
        RubElHizbTafsirsResponse400,
        RubElHizbTafsirsResponse401,
        RubElHizbTafsirsResponse403,
        RubElHizbTafsirsResponse404,
        RubElHizbTafsirsResponse422,
        RubElHizbTafsirsResponse429,
        RubElHizbTafsirsResponse500,
        RubElHizbTafsirsResponse502,
        RubElHizbTafsirsResponse503,
        RubElHizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Rub el Hizb

     Get list of tafsirs for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RubElHizbTafsirsResponse200, RubElHizbTafsirsResponse400, RubElHizbTafsirsResponse401, RubElHizbTafsirsResponse403, RubElHizbTafsirsResponse404, RubElHizbTafsirsResponse422, RubElHizbTafsirsResponse429, RubElHizbTafsirsResponse500, RubElHizbTafsirsResponse502, RubElHizbTafsirsResponse503, RubElHizbTafsirsResponse504]]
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
        RubElHizbTafsirsResponse200,
        RubElHizbTafsirsResponse400,
        RubElHizbTafsirsResponse401,
        RubElHizbTafsirsResponse403,
        RubElHizbTafsirsResponse404,
        RubElHizbTafsirsResponse422,
        RubElHizbTafsirsResponse429,
        RubElHizbTafsirsResponse500,
        RubElHizbTafsirsResponse502,
        RubElHizbTafsirsResponse503,
        RubElHizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Rub el Hizb

     Get list of tafsirs for a specific Rub el Hizb.

    Args:
        resource_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RubElHizbTafsirsResponse200, RubElHizbTafsirsResponse400, RubElHizbTafsirsResponse401, RubElHizbTafsirsResponse403, RubElHizbTafsirsResponse404, RubElHizbTafsirsResponse422, RubElHizbTafsirsResponse429, RubElHizbTafsirsResponse500, RubElHizbTafsirsResponse502, RubElHizbTafsirsResponse503, RubElHizbTafsirsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            rub_el_hizb_number=rub_el_hizb_number,
            client=client,
        )
    ).parsed
