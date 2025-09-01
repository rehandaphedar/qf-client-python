from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.hizb_recitations_response_200 import HizbRecitationsResponse200
from ...models.hizb_recitations_response_400 import HizbRecitationsResponse400
from ...models.hizb_recitations_response_401 import HizbRecitationsResponse401
from ...models.hizb_recitations_response_403 import HizbRecitationsResponse403
from ...models.hizb_recitations_response_404 import HizbRecitationsResponse404
from ...models.hizb_recitations_response_422 import HizbRecitationsResponse422
from ...models.hizb_recitations_response_429 import HizbRecitationsResponse429
from ...models.hizb_recitations_response_500 import HizbRecitationsResponse500
from ...models.hizb_recitations_response_502 import HizbRecitationsResponse502
from ...models.hizb_recitations_response_503 import HizbRecitationsResponse503
from ...models.hizb_recitations_response_504 import HizbRecitationsResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    hizb_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_hizb/{hizb_number}".format(
            recitation_id=recitation_id,
            hizb_number=hizb_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        HizbRecitationsResponse200,
        HizbRecitationsResponse400,
        HizbRecitationsResponse401,
        HizbRecitationsResponse403,
        HizbRecitationsResponse404,
        HizbRecitationsResponse422,
        HizbRecitationsResponse429,
        HizbRecitationsResponse500,
        HizbRecitationsResponse502,
        HizbRecitationsResponse503,
        HizbRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = HizbRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = HizbRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = HizbRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HizbRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = HizbRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = HizbRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = HizbRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = HizbRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = HizbRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = HizbRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = HizbRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        HizbRecitationsResponse200,
        HizbRecitationsResponse400,
        HizbRecitationsResponse401,
        HizbRecitationsResponse403,
        HizbRecitationsResponse404,
        HizbRecitationsResponse422,
        HizbRecitationsResponse429,
        HizbRecitationsResponse500,
        HizbRecitationsResponse502,
        HizbRecitationsResponse503,
        HizbRecitationsResponse504,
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
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        HizbRecitationsResponse200,
        HizbRecitationsResponse400,
        HizbRecitationsResponse401,
        HizbRecitationsResponse403,
        HizbRecitationsResponse404,
        HizbRecitationsResponse422,
        HizbRecitationsResponse429,
        HizbRecitationsResponse500,
        HizbRecitationsResponse502,
        HizbRecitationsResponse503,
        HizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Hizb

     Get list of ayah AudioFile for a Hizb.

    Args:
        recitation_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[HizbRecitationsResponse200, HizbRecitationsResponse400, HizbRecitationsResponse401, HizbRecitationsResponse403, HizbRecitationsResponse404, HizbRecitationsResponse422, HizbRecitationsResponse429, HizbRecitationsResponse500, HizbRecitationsResponse502, HizbRecitationsResponse503, HizbRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        hizb_number=hizb_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        HizbRecitationsResponse200,
        HizbRecitationsResponse400,
        HizbRecitationsResponse401,
        HizbRecitationsResponse403,
        HizbRecitationsResponse404,
        HizbRecitationsResponse422,
        HizbRecitationsResponse429,
        HizbRecitationsResponse500,
        HizbRecitationsResponse502,
        HizbRecitationsResponse503,
        HizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Hizb

     Get list of ayah AudioFile for a Hizb.

    Args:
        recitation_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[HizbRecitationsResponse200, HizbRecitationsResponse400, HizbRecitationsResponse401, HizbRecitationsResponse403, HizbRecitationsResponse404, HizbRecitationsResponse422, HizbRecitationsResponse429, HizbRecitationsResponse500, HizbRecitationsResponse502, HizbRecitationsResponse503, HizbRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        hizb_number=hizb_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        HizbRecitationsResponse200,
        HizbRecitationsResponse400,
        HizbRecitationsResponse401,
        HizbRecitationsResponse403,
        HizbRecitationsResponse404,
        HizbRecitationsResponse422,
        HizbRecitationsResponse429,
        HizbRecitationsResponse500,
        HizbRecitationsResponse502,
        HizbRecitationsResponse503,
        HizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Hizb

     Get list of ayah AudioFile for a Hizb.

    Args:
        recitation_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[HizbRecitationsResponse200, HizbRecitationsResponse400, HizbRecitationsResponse401, HizbRecitationsResponse403, HizbRecitationsResponse404, HizbRecitationsResponse422, HizbRecitationsResponse429, HizbRecitationsResponse500, HizbRecitationsResponse502, HizbRecitationsResponse503, HizbRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        hizb_number=hizb_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        HizbRecitationsResponse200,
        HizbRecitationsResponse400,
        HizbRecitationsResponse401,
        HizbRecitationsResponse403,
        HizbRecitationsResponse404,
        HizbRecitationsResponse422,
        HizbRecitationsResponse429,
        HizbRecitationsResponse500,
        HizbRecitationsResponse502,
        HizbRecitationsResponse503,
        HizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Hizb

     Get list of ayah AudioFile for a Hizb.

    Args:
        recitation_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[HizbRecitationsResponse200, HizbRecitationsResponse400, HizbRecitationsResponse401, HizbRecitationsResponse403, HizbRecitationsResponse404, HizbRecitationsResponse422, HizbRecitationsResponse429, HizbRecitationsResponse500, HizbRecitationsResponse502, HizbRecitationsResponse503, HizbRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            hizb_number=hizb_number,
            client=client,
        )
    ).parsed
