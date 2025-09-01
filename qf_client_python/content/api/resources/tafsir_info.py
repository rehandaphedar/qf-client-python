from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tafsir_info_response_200 import TafsirInfoResponse200
from ...models.tafsir_info_response_400 import TafsirInfoResponse400
from ...models.tafsir_info_response_401 import TafsirInfoResponse401
from ...models.tafsir_info_response_403 import TafsirInfoResponse403
from ...models.tafsir_info_response_404 import TafsirInfoResponse404
from ...models.tafsir_info_response_422 import TafsirInfoResponse422
from ...models.tafsir_info_response_429 import TafsirInfoResponse429
from ...models.tafsir_info_response_500 import TafsirInfoResponse500
from ...models.tafsir_info_response_502 import TafsirInfoResponse502
from ...models.tafsir_info_response_503 import TafsirInfoResponse503
from ...models.tafsir_info_response_504 import TafsirInfoResponse504
from ...types import Response


def _get_kwargs(
    tafsir_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/tafsirs/{tafsir_id}/info".format(
            tafsir_id=tafsir_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        TafsirInfoResponse200,
        TafsirInfoResponse400,
        TafsirInfoResponse401,
        TafsirInfoResponse403,
        TafsirInfoResponse404,
        TafsirInfoResponse422,
        TafsirInfoResponse429,
        TafsirInfoResponse500,
        TafsirInfoResponse502,
        TafsirInfoResponse503,
        TafsirInfoResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = TafsirInfoResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TafsirInfoResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TafsirInfoResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = TafsirInfoResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TafsirInfoResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TafsirInfoResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TafsirInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TafsirInfoResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = TafsirInfoResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = TafsirInfoResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = TafsirInfoResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        TafsirInfoResponse200,
        TafsirInfoResponse400,
        TafsirInfoResponse401,
        TafsirInfoResponse403,
        TafsirInfoResponse404,
        TafsirInfoResponse422,
        TafsirInfoResponse429,
        TafsirInfoResponse500,
        TafsirInfoResponse502,
        TafsirInfoResponse503,
        TafsirInfoResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tafsir_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        TafsirInfoResponse200,
        TafsirInfoResponse400,
        TafsirInfoResponse401,
        TafsirInfoResponse403,
        TafsirInfoResponse404,
        TafsirInfoResponse422,
        TafsirInfoResponse429,
        TafsirInfoResponse500,
        TafsirInfoResponse502,
        TafsirInfoResponse503,
        TafsirInfoResponse504,
    ]
]:
    """Tafsir Info

     Get the information of a specific tafsir. Could include information about the author, when it was
    published etc.

    Args:
        tafsir_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TafsirInfoResponse200, TafsirInfoResponse400, TafsirInfoResponse401, TafsirInfoResponse403, TafsirInfoResponse404, TafsirInfoResponse422, TafsirInfoResponse429, TafsirInfoResponse500, TafsirInfoResponse502, TafsirInfoResponse503, TafsirInfoResponse504]]
    """

    kwargs = _get_kwargs(
        tafsir_id=tafsir_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tafsir_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        TafsirInfoResponse200,
        TafsirInfoResponse400,
        TafsirInfoResponse401,
        TafsirInfoResponse403,
        TafsirInfoResponse404,
        TafsirInfoResponse422,
        TafsirInfoResponse429,
        TafsirInfoResponse500,
        TafsirInfoResponse502,
        TafsirInfoResponse503,
        TafsirInfoResponse504,
    ]
]:
    """Tafsir Info

     Get the information of a specific tafsir. Could include information about the author, when it was
    published etc.

    Args:
        tafsir_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TafsirInfoResponse200, TafsirInfoResponse400, TafsirInfoResponse401, TafsirInfoResponse403, TafsirInfoResponse404, TafsirInfoResponse422, TafsirInfoResponse429, TafsirInfoResponse500, TafsirInfoResponse502, TafsirInfoResponse503, TafsirInfoResponse504]
    """

    return sync_detailed(
        tafsir_id=tafsir_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    tafsir_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        TafsirInfoResponse200,
        TafsirInfoResponse400,
        TafsirInfoResponse401,
        TafsirInfoResponse403,
        TafsirInfoResponse404,
        TafsirInfoResponse422,
        TafsirInfoResponse429,
        TafsirInfoResponse500,
        TafsirInfoResponse502,
        TafsirInfoResponse503,
        TafsirInfoResponse504,
    ]
]:
    """Tafsir Info

     Get the information of a specific tafsir. Could include information about the author, when it was
    published etc.

    Args:
        tafsir_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TafsirInfoResponse200, TafsirInfoResponse400, TafsirInfoResponse401, TafsirInfoResponse403, TafsirInfoResponse404, TafsirInfoResponse422, TafsirInfoResponse429, TafsirInfoResponse500, TafsirInfoResponse502, TafsirInfoResponse503, TafsirInfoResponse504]]
    """

    kwargs = _get_kwargs(
        tafsir_id=tafsir_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tafsir_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        TafsirInfoResponse200,
        TafsirInfoResponse400,
        TafsirInfoResponse401,
        TafsirInfoResponse403,
        TafsirInfoResponse404,
        TafsirInfoResponse422,
        TafsirInfoResponse429,
        TafsirInfoResponse500,
        TafsirInfoResponse502,
        TafsirInfoResponse503,
        TafsirInfoResponse504,
    ]
]:
    """Tafsir Info

     Get the information of a specific tafsir. Could include information about the author, when it was
    published etc.

    Args:
        tafsir_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TafsirInfoResponse200, TafsirInfoResponse400, TafsirInfoResponse401, TafsirInfoResponse403, TafsirInfoResponse404, TafsirInfoResponse422, TafsirInfoResponse429, TafsirInfoResponse500, TafsirInfoResponse502, TafsirInfoResponse503, TafsirInfoResponse504]
    """

    return (
        await asyncio_detailed(
            tafsir_id=tafsir_id,
            client=client,
        )
    ).parsed
