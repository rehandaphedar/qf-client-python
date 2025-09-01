from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.juz_recitations_response_200 import JuzRecitationsResponse200
from ...models.juz_recitations_response_400 import JuzRecitationsResponse400
from ...models.juz_recitations_response_401 import JuzRecitationsResponse401
from ...models.juz_recitations_response_403 import JuzRecitationsResponse403
from ...models.juz_recitations_response_404 import JuzRecitationsResponse404
from ...models.juz_recitations_response_422 import JuzRecitationsResponse422
from ...models.juz_recitations_response_429 import JuzRecitationsResponse429
from ...models.juz_recitations_response_500 import JuzRecitationsResponse500
from ...models.juz_recitations_response_502 import JuzRecitationsResponse502
from ...models.juz_recitations_response_503 import JuzRecitationsResponse503
from ...models.juz_recitations_response_504 import JuzRecitationsResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    juz_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_juz/{juz_number}".format(
            recitation_id=recitation_id,
            juz_number=juz_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        JuzRecitationsResponse200,
        JuzRecitationsResponse400,
        JuzRecitationsResponse401,
        JuzRecitationsResponse403,
        JuzRecitationsResponse404,
        JuzRecitationsResponse422,
        JuzRecitationsResponse429,
        JuzRecitationsResponse500,
        JuzRecitationsResponse502,
        JuzRecitationsResponse503,
        JuzRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = JuzRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = JuzRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = JuzRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = JuzRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = JuzRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = JuzRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = JuzRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = JuzRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = JuzRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = JuzRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = JuzRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        JuzRecitationsResponse200,
        JuzRecitationsResponse400,
        JuzRecitationsResponse401,
        JuzRecitationsResponse403,
        JuzRecitationsResponse404,
        JuzRecitationsResponse422,
        JuzRecitationsResponse429,
        JuzRecitationsResponse500,
        JuzRecitationsResponse502,
        JuzRecitationsResponse503,
        JuzRecitationsResponse504,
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
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        JuzRecitationsResponse200,
        JuzRecitationsResponse400,
        JuzRecitationsResponse401,
        JuzRecitationsResponse403,
        JuzRecitationsResponse404,
        JuzRecitationsResponse422,
        JuzRecitationsResponse429,
        JuzRecitationsResponse500,
        JuzRecitationsResponse502,
        JuzRecitationsResponse503,
        JuzRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Juz

     Get list of ayah AudioFile for a juz.

    Args:
        recitation_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[JuzRecitationsResponse200, JuzRecitationsResponse400, JuzRecitationsResponse401, JuzRecitationsResponse403, JuzRecitationsResponse404, JuzRecitationsResponse422, JuzRecitationsResponse429, JuzRecitationsResponse500, JuzRecitationsResponse502, JuzRecitationsResponse503, JuzRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        juz_number=juz_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        JuzRecitationsResponse200,
        JuzRecitationsResponse400,
        JuzRecitationsResponse401,
        JuzRecitationsResponse403,
        JuzRecitationsResponse404,
        JuzRecitationsResponse422,
        JuzRecitationsResponse429,
        JuzRecitationsResponse500,
        JuzRecitationsResponse502,
        JuzRecitationsResponse503,
        JuzRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Juz

     Get list of ayah AudioFile for a juz.

    Args:
        recitation_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[JuzRecitationsResponse200, JuzRecitationsResponse400, JuzRecitationsResponse401, JuzRecitationsResponse403, JuzRecitationsResponse404, JuzRecitationsResponse422, JuzRecitationsResponse429, JuzRecitationsResponse500, JuzRecitationsResponse502, JuzRecitationsResponse503, JuzRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        juz_number=juz_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        JuzRecitationsResponse200,
        JuzRecitationsResponse400,
        JuzRecitationsResponse401,
        JuzRecitationsResponse403,
        JuzRecitationsResponse404,
        JuzRecitationsResponse422,
        JuzRecitationsResponse429,
        JuzRecitationsResponse500,
        JuzRecitationsResponse502,
        JuzRecitationsResponse503,
        JuzRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Juz

     Get list of ayah AudioFile for a juz.

    Args:
        recitation_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[JuzRecitationsResponse200, JuzRecitationsResponse400, JuzRecitationsResponse401, JuzRecitationsResponse403, JuzRecitationsResponse404, JuzRecitationsResponse422, JuzRecitationsResponse429, JuzRecitationsResponse500, JuzRecitationsResponse502, JuzRecitationsResponse503, JuzRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        juz_number=juz_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        JuzRecitationsResponse200,
        JuzRecitationsResponse400,
        JuzRecitationsResponse401,
        JuzRecitationsResponse403,
        JuzRecitationsResponse404,
        JuzRecitationsResponse422,
        JuzRecitationsResponse429,
        JuzRecitationsResponse500,
        JuzRecitationsResponse502,
        JuzRecitationsResponse503,
        JuzRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Juz

     Get list of ayah AudioFile for a juz.

    Args:
        recitation_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[JuzRecitationsResponse200, JuzRecitationsResponse400, JuzRecitationsResponse401, JuzRecitationsResponse403, JuzRecitationsResponse404, JuzRecitationsResponse422, JuzRecitationsResponse429, JuzRecitationsResponse500, JuzRecitationsResponse502, JuzRecitationsResponse503, JuzRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            juz_number=juz_number,
            client=client,
        )
    ).parsed
