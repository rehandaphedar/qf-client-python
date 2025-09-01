from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recitation_info_response_200 import RecitationInfoResponse200
from ...models.recitation_info_response_400 import RecitationInfoResponse400
from ...models.recitation_info_response_401 import RecitationInfoResponse401
from ...models.recitation_info_response_403 import RecitationInfoResponse403
from ...models.recitation_info_response_404 import RecitationInfoResponse404
from ...models.recitation_info_response_422 import RecitationInfoResponse422
from ...models.recitation_info_response_429 import RecitationInfoResponse429
from ...models.recitation_info_response_500 import RecitationInfoResponse500
from ...models.recitation_info_response_502 import RecitationInfoResponse502
from ...models.recitation_info_response_503 import RecitationInfoResponse503
from ...models.recitation_info_response_504 import RecitationInfoResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/recitations/{recitation_id}/info".format(
            recitation_id=recitation_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RecitationInfoResponse200,
        RecitationInfoResponse400,
        RecitationInfoResponse401,
        RecitationInfoResponse403,
        RecitationInfoResponse404,
        RecitationInfoResponse422,
        RecitationInfoResponse429,
        RecitationInfoResponse500,
        RecitationInfoResponse502,
        RecitationInfoResponse503,
        RecitationInfoResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RecitationInfoResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RecitationInfoResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RecitationInfoResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RecitationInfoResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RecitationInfoResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RecitationInfoResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RecitationInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RecitationInfoResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RecitationInfoResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RecitationInfoResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RecitationInfoResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RecitationInfoResponse200,
        RecitationInfoResponse400,
        RecitationInfoResponse401,
        RecitationInfoResponse403,
        RecitationInfoResponse404,
        RecitationInfoResponse422,
        RecitationInfoResponse429,
        RecitationInfoResponse500,
        RecitationInfoResponse502,
        RecitationInfoResponse503,
        RecitationInfoResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    recitation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RecitationInfoResponse200,
        RecitationInfoResponse400,
        RecitationInfoResponse401,
        RecitationInfoResponse403,
        RecitationInfoResponse404,
        RecitationInfoResponse422,
        RecitationInfoResponse429,
        RecitationInfoResponse500,
        RecitationInfoResponse502,
        RecitationInfoResponse503,
        RecitationInfoResponse504,
    ]
]:
    """Recitation Info

     Get information of a specific recitation. Could include detail about the reciter, recitation style.
    When and who recorded it etc.

    Args:
        recitation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationInfoResponse200, RecitationInfoResponse400, RecitationInfoResponse401, RecitationInfoResponse403, RecitationInfoResponse404, RecitationInfoResponse422, RecitationInfoResponse429, RecitationInfoResponse500, RecitationInfoResponse502, RecitationInfoResponse503, RecitationInfoResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RecitationInfoResponse200,
        RecitationInfoResponse400,
        RecitationInfoResponse401,
        RecitationInfoResponse403,
        RecitationInfoResponse404,
        RecitationInfoResponse422,
        RecitationInfoResponse429,
        RecitationInfoResponse500,
        RecitationInfoResponse502,
        RecitationInfoResponse503,
        RecitationInfoResponse504,
    ]
]:
    """Recitation Info

     Get information of a specific recitation. Could include detail about the reciter, recitation style.
    When and who recorded it etc.

    Args:
        recitation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationInfoResponse200, RecitationInfoResponse400, RecitationInfoResponse401, RecitationInfoResponse403, RecitationInfoResponse404, RecitationInfoResponse422, RecitationInfoResponse429, RecitationInfoResponse500, RecitationInfoResponse502, RecitationInfoResponse503, RecitationInfoResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RecitationInfoResponse200,
        RecitationInfoResponse400,
        RecitationInfoResponse401,
        RecitationInfoResponse403,
        RecitationInfoResponse404,
        RecitationInfoResponse422,
        RecitationInfoResponse429,
        RecitationInfoResponse500,
        RecitationInfoResponse502,
        RecitationInfoResponse503,
        RecitationInfoResponse504,
    ]
]:
    """Recitation Info

     Get information of a specific recitation. Could include detail about the reciter, recitation style.
    When and who recorded it etc.

    Args:
        recitation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationInfoResponse200, RecitationInfoResponse400, RecitationInfoResponse401, RecitationInfoResponse403, RecitationInfoResponse404, RecitationInfoResponse422, RecitationInfoResponse429, RecitationInfoResponse500, RecitationInfoResponse502, RecitationInfoResponse503, RecitationInfoResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RecitationInfoResponse200,
        RecitationInfoResponse400,
        RecitationInfoResponse401,
        RecitationInfoResponse403,
        RecitationInfoResponse404,
        RecitationInfoResponse422,
        RecitationInfoResponse429,
        RecitationInfoResponse500,
        RecitationInfoResponse502,
        RecitationInfoResponse503,
        RecitationInfoResponse504,
    ]
]:
    """Recitation Info

     Get information of a specific recitation. Could include detail about the reciter, recitation style.
    When and who recorded it etc.

    Args:
        recitation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationInfoResponse200, RecitationInfoResponse400, RecitationInfoResponse401, RecitationInfoResponse403, RecitationInfoResponse404, RecitationInfoResponse422, RecitationInfoResponse429, RecitationInfoResponse500, RecitationInfoResponse502, RecitationInfoResponse503, RecitationInfoResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            client=client,
        )
    ).parsed
