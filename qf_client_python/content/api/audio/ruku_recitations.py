from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ruku_recitations_response_200 import RukuRecitationsResponse200
from ...models.ruku_recitations_response_400 import RukuRecitationsResponse400
from ...models.ruku_recitations_response_401 import RukuRecitationsResponse401
from ...models.ruku_recitations_response_403 import RukuRecitationsResponse403
from ...models.ruku_recitations_response_404 import RukuRecitationsResponse404
from ...models.ruku_recitations_response_422 import RukuRecitationsResponse422
from ...models.ruku_recitations_response_429 import RukuRecitationsResponse429
from ...models.ruku_recitations_response_500 import RukuRecitationsResponse500
from ...models.ruku_recitations_response_502 import RukuRecitationsResponse502
from ...models.ruku_recitations_response_503 import RukuRecitationsResponse503
from ...models.ruku_recitations_response_504 import RukuRecitationsResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    ruku_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_ruku/{ruku_number}".format(
            recitation_id=recitation_id,
            ruku_number=ruku_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RukuRecitationsResponse200,
        RukuRecitationsResponse400,
        RukuRecitationsResponse401,
        RukuRecitationsResponse403,
        RukuRecitationsResponse404,
        RukuRecitationsResponse422,
        RukuRecitationsResponse429,
        RukuRecitationsResponse500,
        RukuRecitationsResponse502,
        RukuRecitationsResponse503,
        RukuRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RukuRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RukuRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RukuRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RukuRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RukuRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RukuRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RukuRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RukuRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RukuRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RukuRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RukuRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RukuRecitationsResponse200,
        RukuRecitationsResponse400,
        RukuRecitationsResponse401,
        RukuRecitationsResponse403,
        RukuRecitationsResponse404,
        RukuRecitationsResponse422,
        RukuRecitationsResponse429,
        RukuRecitationsResponse500,
        RukuRecitationsResponse502,
        RukuRecitationsResponse503,
        RukuRecitationsResponse504,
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
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RukuRecitationsResponse200,
        RukuRecitationsResponse400,
        RukuRecitationsResponse401,
        RukuRecitationsResponse403,
        RukuRecitationsResponse404,
        RukuRecitationsResponse422,
        RukuRecitationsResponse429,
        RukuRecitationsResponse500,
        RukuRecitationsResponse502,
        RukuRecitationsResponse503,
        RukuRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Ruku

     Get list of ayah recitations for a Ruku.

    Args:
        recitation_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RukuRecitationsResponse200, RukuRecitationsResponse400, RukuRecitationsResponse401, RukuRecitationsResponse403, RukuRecitationsResponse404, RukuRecitationsResponse422, RukuRecitationsResponse429, RukuRecitationsResponse500, RukuRecitationsResponse502, RukuRecitationsResponse503, RukuRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        ruku_number=ruku_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RukuRecitationsResponse200,
        RukuRecitationsResponse400,
        RukuRecitationsResponse401,
        RukuRecitationsResponse403,
        RukuRecitationsResponse404,
        RukuRecitationsResponse422,
        RukuRecitationsResponse429,
        RukuRecitationsResponse500,
        RukuRecitationsResponse502,
        RukuRecitationsResponse503,
        RukuRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Ruku

     Get list of ayah recitations for a Ruku.

    Args:
        recitation_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RukuRecitationsResponse200, RukuRecitationsResponse400, RukuRecitationsResponse401, RukuRecitationsResponse403, RukuRecitationsResponse404, RukuRecitationsResponse422, RukuRecitationsResponse429, RukuRecitationsResponse500, RukuRecitationsResponse502, RukuRecitationsResponse503, RukuRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        ruku_number=ruku_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RukuRecitationsResponse200,
        RukuRecitationsResponse400,
        RukuRecitationsResponse401,
        RukuRecitationsResponse403,
        RukuRecitationsResponse404,
        RukuRecitationsResponse422,
        RukuRecitationsResponse429,
        RukuRecitationsResponse500,
        RukuRecitationsResponse502,
        RukuRecitationsResponse503,
        RukuRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Ruku

     Get list of ayah recitations for a Ruku.

    Args:
        recitation_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RukuRecitationsResponse200, RukuRecitationsResponse400, RukuRecitationsResponse401, RukuRecitationsResponse403, RukuRecitationsResponse404, RukuRecitationsResponse422, RukuRecitationsResponse429, RukuRecitationsResponse500, RukuRecitationsResponse502, RukuRecitationsResponse503, RukuRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        ruku_number=ruku_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RukuRecitationsResponse200,
        RukuRecitationsResponse400,
        RukuRecitationsResponse401,
        RukuRecitationsResponse403,
        RukuRecitationsResponse404,
        RukuRecitationsResponse422,
        RukuRecitationsResponse429,
        RukuRecitationsResponse500,
        RukuRecitationsResponse502,
        RukuRecitationsResponse503,
        RukuRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Ruku

     Get list of ayah recitations for a Ruku.

    Args:
        recitation_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RukuRecitationsResponse200, RukuRecitationsResponse400, RukuRecitationsResponse401, RukuRecitationsResponse403, RukuRecitationsResponse404, RukuRecitationsResponse422, RukuRecitationsResponse429, RukuRecitationsResponse500, RukuRecitationsResponse502, RukuRecitationsResponse503, RukuRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            ruku_number=ruku_number,
            client=client,
        )
    ).parsed
