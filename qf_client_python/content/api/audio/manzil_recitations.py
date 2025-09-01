from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.manzil_recitations_response_200 import ManzilRecitationsResponse200
from ...models.manzil_recitations_response_400 import ManzilRecitationsResponse400
from ...models.manzil_recitations_response_401 import ManzilRecitationsResponse401
from ...models.manzil_recitations_response_403 import ManzilRecitationsResponse403
from ...models.manzil_recitations_response_404 import ManzilRecitationsResponse404
from ...models.manzil_recitations_response_422 import ManzilRecitationsResponse422
from ...models.manzil_recitations_response_429 import ManzilRecitationsResponse429
from ...models.manzil_recitations_response_500 import ManzilRecitationsResponse500
from ...models.manzil_recitations_response_502 import ManzilRecitationsResponse502
from ...models.manzil_recitations_response_503 import ManzilRecitationsResponse503
from ...models.manzil_recitations_response_504 import ManzilRecitationsResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    manzil_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_manzil/{manzil_number}".format(
            recitation_id=recitation_id,
            manzil_number=manzil_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ManzilRecitationsResponse200,
        ManzilRecitationsResponse400,
        ManzilRecitationsResponse401,
        ManzilRecitationsResponse403,
        ManzilRecitationsResponse404,
        ManzilRecitationsResponse422,
        ManzilRecitationsResponse429,
        ManzilRecitationsResponse500,
        ManzilRecitationsResponse502,
        ManzilRecitationsResponse503,
        ManzilRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ManzilRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ManzilRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ManzilRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ManzilRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ManzilRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ManzilRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ManzilRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ManzilRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ManzilRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ManzilRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ManzilRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ManzilRecitationsResponse200,
        ManzilRecitationsResponse400,
        ManzilRecitationsResponse401,
        ManzilRecitationsResponse403,
        ManzilRecitationsResponse404,
        ManzilRecitationsResponse422,
        ManzilRecitationsResponse429,
        ManzilRecitationsResponse500,
        ManzilRecitationsResponse502,
        ManzilRecitationsResponse503,
        ManzilRecitationsResponse504,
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
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ManzilRecitationsResponse200,
        ManzilRecitationsResponse400,
        ManzilRecitationsResponse401,
        ManzilRecitationsResponse403,
        ManzilRecitationsResponse404,
        ManzilRecitationsResponse422,
        ManzilRecitationsResponse429,
        ManzilRecitationsResponse500,
        ManzilRecitationsResponse502,
        ManzilRecitationsResponse503,
        ManzilRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Manzil

     Get list of ayah recitations for a Manzil.

    Args:
        recitation_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ManzilRecitationsResponse200, ManzilRecitationsResponse400, ManzilRecitationsResponse401, ManzilRecitationsResponse403, ManzilRecitationsResponse404, ManzilRecitationsResponse422, ManzilRecitationsResponse429, ManzilRecitationsResponse500, ManzilRecitationsResponse502, ManzilRecitationsResponse503, ManzilRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        manzil_number=manzil_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ManzilRecitationsResponse200,
        ManzilRecitationsResponse400,
        ManzilRecitationsResponse401,
        ManzilRecitationsResponse403,
        ManzilRecitationsResponse404,
        ManzilRecitationsResponse422,
        ManzilRecitationsResponse429,
        ManzilRecitationsResponse500,
        ManzilRecitationsResponse502,
        ManzilRecitationsResponse503,
        ManzilRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Manzil

     Get list of ayah recitations for a Manzil.

    Args:
        recitation_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ManzilRecitationsResponse200, ManzilRecitationsResponse400, ManzilRecitationsResponse401, ManzilRecitationsResponse403, ManzilRecitationsResponse404, ManzilRecitationsResponse422, ManzilRecitationsResponse429, ManzilRecitationsResponse500, ManzilRecitationsResponse502, ManzilRecitationsResponse503, ManzilRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        manzil_number=manzil_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ManzilRecitationsResponse200,
        ManzilRecitationsResponse400,
        ManzilRecitationsResponse401,
        ManzilRecitationsResponse403,
        ManzilRecitationsResponse404,
        ManzilRecitationsResponse422,
        ManzilRecitationsResponse429,
        ManzilRecitationsResponse500,
        ManzilRecitationsResponse502,
        ManzilRecitationsResponse503,
        ManzilRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Manzil

     Get list of ayah recitations for a Manzil.

    Args:
        recitation_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ManzilRecitationsResponse200, ManzilRecitationsResponse400, ManzilRecitationsResponse401, ManzilRecitationsResponse403, ManzilRecitationsResponse404, ManzilRecitationsResponse422, ManzilRecitationsResponse429, ManzilRecitationsResponse500, ManzilRecitationsResponse502, ManzilRecitationsResponse503, ManzilRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        manzil_number=manzil_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ManzilRecitationsResponse200,
        ManzilRecitationsResponse400,
        ManzilRecitationsResponse401,
        ManzilRecitationsResponse403,
        ManzilRecitationsResponse404,
        ManzilRecitationsResponse422,
        ManzilRecitationsResponse429,
        ManzilRecitationsResponse500,
        ManzilRecitationsResponse502,
        ManzilRecitationsResponse503,
        ManzilRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Manzil

     Get list of ayah recitations for a Manzil.

    Args:
        recitation_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ManzilRecitationsResponse200, ManzilRecitationsResponse400, ManzilRecitationsResponse401, ManzilRecitationsResponse403, ManzilRecitationsResponse404, ManzilRecitationsResponse422, ManzilRecitationsResponse429, ManzilRecitationsResponse500, ManzilRecitationsResponse502, ManzilRecitationsResponse503, ManzilRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            manzil_number=manzil_number,
            client=client,
        )
    ).parsed
