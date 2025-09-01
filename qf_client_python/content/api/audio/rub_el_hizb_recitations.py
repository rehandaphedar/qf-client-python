from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rub_el_hizb_recitations_response_200 import (
    RubElHizbRecitationsResponse200,
)
from ...models.rub_el_hizb_recitations_response_400 import (
    RubElHizbRecitationsResponse400,
)
from ...models.rub_el_hizb_recitations_response_401 import (
    RubElHizbRecitationsResponse401,
)
from ...models.rub_el_hizb_recitations_response_403 import (
    RubElHizbRecitationsResponse403,
)
from ...models.rub_el_hizb_recitations_response_404 import (
    RubElHizbRecitationsResponse404,
)
from ...models.rub_el_hizb_recitations_response_422 import (
    RubElHizbRecitationsResponse422,
)
from ...models.rub_el_hizb_recitations_response_429 import (
    RubElHizbRecitationsResponse429,
)
from ...models.rub_el_hizb_recitations_response_500 import (
    RubElHizbRecitationsResponse500,
)
from ...models.rub_el_hizb_recitations_response_502 import (
    RubElHizbRecitationsResponse502,
)
from ...models.rub_el_hizb_recitations_response_503 import (
    RubElHizbRecitationsResponse503,
)
from ...models.rub_el_hizb_recitations_response_504 import (
    RubElHizbRecitationsResponse504,
)
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    rub_el_hizb_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_rub/{rub_el_hizb_number}".format(
            recitation_id=recitation_id,
            rub_el_hizb_number=rub_el_hizb_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RubElHizbRecitationsResponse200,
        RubElHizbRecitationsResponse400,
        RubElHizbRecitationsResponse401,
        RubElHizbRecitationsResponse403,
        RubElHizbRecitationsResponse404,
        RubElHizbRecitationsResponse422,
        RubElHizbRecitationsResponse429,
        RubElHizbRecitationsResponse500,
        RubElHizbRecitationsResponse502,
        RubElHizbRecitationsResponse503,
        RubElHizbRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RubElHizbRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RubElHizbRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RubElHizbRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RubElHizbRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RubElHizbRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RubElHizbRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RubElHizbRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RubElHizbRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RubElHizbRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RubElHizbRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RubElHizbRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RubElHizbRecitationsResponse200,
        RubElHizbRecitationsResponse400,
        RubElHizbRecitationsResponse401,
        RubElHizbRecitationsResponse403,
        RubElHizbRecitationsResponse404,
        RubElHizbRecitationsResponse422,
        RubElHizbRecitationsResponse429,
        RubElHizbRecitationsResponse500,
        RubElHizbRecitationsResponse502,
        RubElHizbRecitationsResponse503,
        RubElHizbRecitationsResponse504,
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
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RubElHizbRecitationsResponse200,
        RubElHizbRecitationsResponse400,
        RubElHizbRecitationsResponse401,
        RubElHizbRecitationsResponse403,
        RubElHizbRecitationsResponse404,
        RubElHizbRecitationsResponse422,
        RubElHizbRecitationsResponse429,
        RubElHizbRecitationsResponse500,
        RubElHizbRecitationsResponse502,
        RubElHizbRecitationsResponse503,
        RubElHizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Rub el Hizb

     Get list of ayah AudioFile for a Rub el Hizb.

    Args:
        recitation_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RubElHizbRecitationsResponse200, RubElHizbRecitationsResponse400, RubElHizbRecitationsResponse401, RubElHizbRecitationsResponse403, RubElHizbRecitationsResponse404, RubElHizbRecitationsResponse422, RubElHizbRecitationsResponse429, RubElHizbRecitationsResponse500, RubElHizbRecitationsResponse502, RubElHizbRecitationsResponse503, RubElHizbRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        rub_el_hizb_number=rub_el_hizb_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RubElHizbRecitationsResponse200,
        RubElHizbRecitationsResponse400,
        RubElHizbRecitationsResponse401,
        RubElHizbRecitationsResponse403,
        RubElHizbRecitationsResponse404,
        RubElHizbRecitationsResponse422,
        RubElHizbRecitationsResponse429,
        RubElHizbRecitationsResponse500,
        RubElHizbRecitationsResponse502,
        RubElHizbRecitationsResponse503,
        RubElHizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Rub el Hizb

     Get list of ayah AudioFile for a Rub el Hizb.

    Args:
        recitation_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RubElHizbRecitationsResponse200, RubElHizbRecitationsResponse400, RubElHizbRecitationsResponse401, RubElHizbRecitationsResponse403, RubElHizbRecitationsResponse404, RubElHizbRecitationsResponse422, RubElHizbRecitationsResponse429, RubElHizbRecitationsResponse500, RubElHizbRecitationsResponse502, RubElHizbRecitationsResponse503, RubElHizbRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        rub_el_hizb_number=rub_el_hizb_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RubElHizbRecitationsResponse200,
        RubElHizbRecitationsResponse400,
        RubElHizbRecitationsResponse401,
        RubElHizbRecitationsResponse403,
        RubElHizbRecitationsResponse404,
        RubElHizbRecitationsResponse422,
        RubElHizbRecitationsResponse429,
        RubElHizbRecitationsResponse500,
        RubElHizbRecitationsResponse502,
        RubElHizbRecitationsResponse503,
        RubElHizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Rub el Hizb

     Get list of ayah AudioFile for a Rub el Hizb.

    Args:
        recitation_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RubElHizbRecitationsResponse200, RubElHizbRecitationsResponse400, RubElHizbRecitationsResponse401, RubElHizbRecitationsResponse403, RubElHizbRecitationsResponse404, RubElHizbRecitationsResponse422, RubElHizbRecitationsResponse429, RubElHizbRecitationsResponse500, RubElHizbRecitationsResponse502, RubElHizbRecitationsResponse503, RubElHizbRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        rub_el_hizb_number=rub_el_hizb_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    rub_el_hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RubElHizbRecitationsResponse200,
        RubElHizbRecitationsResponse400,
        RubElHizbRecitationsResponse401,
        RubElHizbRecitationsResponse403,
        RubElHizbRecitationsResponse404,
        RubElHizbRecitationsResponse422,
        RubElHizbRecitationsResponse429,
        RubElHizbRecitationsResponse500,
        RubElHizbRecitationsResponse502,
        RubElHizbRecitationsResponse503,
        RubElHizbRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Rub el Hizb

     Get list of ayah AudioFile for a Rub el Hizb.

    Args:
        recitation_id (float):
        rub_el_hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RubElHizbRecitationsResponse200, RubElHizbRecitationsResponse400, RubElHizbRecitationsResponse401, RubElHizbRecitationsResponse403, RubElHizbRecitationsResponse404, RubElHizbRecitationsResponse422, RubElHizbRecitationsResponse429, RubElHizbRecitationsResponse500, RubElHizbRecitationsResponse502, RubElHizbRecitationsResponse503, RubElHizbRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            rub_el_hizb_number=rub_el_hizb_number,
            client=client,
        )
    ).parsed
