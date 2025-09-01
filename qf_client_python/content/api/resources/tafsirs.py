from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tafsirs_response_200 import TafsirsResponse200
from ...models.tafsirs_response_400 import TafsirsResponse400
from ...models.tafsirs_response_401 import TafsirsResponse401
from ...models.tafsirs_response_403 import TafsirsResponse403
from ...models.tafsirs_response_404 import TafsirsResponse404
from ...models.tafsirs_response_422 import TafsirsResponse422
from ...models.tafsirs_response_429 import TafsirsResponse429
from ...models.tafsirs_response_500 import TafsirsResponse500
from ...models.tafsirs_response_502 import TafsirsResponse502
from ...models.tafsirs_response_503 import TafsirsResponse503
from ...models.tafsirs_response_504 import TafsirsResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    language: Union[Unset, str] = "en",
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/tafsirs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        TafsirsResponse200,
        TafsirsResponse400,
        TafsirsResponse401,
        TafsirsResponse403,
        TafsirsResponse404,
        TafsirsResponse422,
        TafsirsResponse429,
        TafsirsResponse500,
        TafsirsResponse502,
        TafsirsResponse503,
        TafsirsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = TafsirsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TafsirsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TafsirsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = TafsirsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TafsirsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TafsirsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TafsirsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TafsirsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = TafsirsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = TafsirsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = TafsirsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        TafsirsResponse200,
        TafsirsResponse400,
        TafsirsResponse401,
        TafsirsResponse403,
        TafsirsResponse404,
        TafsirsResponse422,
        TafsirsResponse429,
        TafsirsResponse500,
        TafsirsResponse502,
        TafsirsResponse503,
        TafsirsResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        TafsirsResponse200,
        TafsirsResponse400,
        TafsirsResponse401,
        TafsirsResponse403,
        TafsirsResponse404,
        TafsirsResponse422,
        TafsirsResponse429,
        TafsirsResponse500,
        TafsirsResponse502,
        TafsirsResponse503,
        TafsirsResponse504,
    ]
]:
    """Tafsirs

     Get list of available tafsirs.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TafsirsResponse200, TafsirsResponse400, TafsirsResponse401, TafsirsResponse403, TafsirsResponse404, TafsirsResponse422, TafsirsResponse429, TafsirsResponse500, TafsirsResponse502, TafsirsResponse503, TafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        language=language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        TafsirsResponse200,
        TafsirsResponse400,
        TafsirsResponse401,
        TafsirsResponse403,
        TafsirsResponse404,
        TafsirsResponse422,
        TafsirsResponse429,
        TafsirsResponse500,
        TafsirsResponse502,
        TafsirsResponse503,
        TafsirsResponse504,
    ]
]:
    """Tafsirs

     Get list of available tafsirs.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TafsirsResponse200, TafsirsResponse400, TafsirsResponse401, TafsirsResponse403, TafsirsResponse404, TafsirsResponse422, TafsirsResponse429, TafsirsResponse500, TafsirsResponse502, TafsirsResponse503, TafsirsResponse504]
    """

    return sync_detailed(
        client=client,
        language=language,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        TafsirsResponse200,
        TafsirsResponse400,
        TafsirsResponse401,
        TafsirsResponse403,
        TafsirsResponse404,
        TafsirsResponse422,
        TafsirsResponse429,
        TafsirsResponse500,
        TafsirsResponse502,
        TafsirsResponse503,
        TafsirsResponse504,
    ]
]:
    """Tafsirs

     Get list of available tafsirs.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TafsirsResponse200, TafsirsResponse400, TafsirsResponse401, TafsirsResponse403, TafsirsResponse404, TafsirsResponse422, TafsirsResponse429, TafsirsResponse500, TafsirsResponse502, TafsirsResponse503, TafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        TafsirsResponse200,
        TafsirsResponse400,
        TafsirsResponse401,
        TafsirsResponse403,
        TafsirsResponse404,
        TafsirsResponse422,
        TafsirsResponse429,
        TafsirsResponse500,
        TafsirsResponse502,
        TafsirsResponse503,
        TafsirsResponse504,
    ]
]:
    """Tafsirs

     Get list of available tafsirs.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TafsirsResponse200, TafsirsResponse400, TafsirsResponse401, TafsirsResponse403, TafsirsResponse404, TafsirsResponse422, TafsirsResponse429, TafsirsResponse500, TafsirsResponse502, TafsirsResponse503, TafsirsResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            language=language,
        )
    ).parsed
