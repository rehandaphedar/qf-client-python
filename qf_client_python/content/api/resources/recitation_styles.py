from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recitation_styles_response_200 import RecitationStylesResponse200
from ...models.recitation_styles_response_400 import RecitationStylesResponse400
from ...models.recitation_styles_response_401 import RecitationStylesResponse401
from ...models.recitation_styles_response_403 import RecitationStylesResponse403
from ...models.recitation_styles_response_404 import RecitationStylesResponse404
from ...models.recitation_styles_response_422 import RecitationStylesResponse422
from ...models.recitation_styles_response_429 import RecitationStylesResponse429
from ...models.recitation_styles_response_500 import RecitationStylesResponse500
from ...models.recitation_styles_response_502 import RecitationStylesResponse502
from ...models.recitation_styles_response_503 import RecitationStylesResponse503
from ...models.recitation_styles_response_504 import RecitationStylesResponse504
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/recitation_styles",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RecitationStylesResponse200,
        RecitationStylesResponse400,
        RecitationStylesResponse401,
        RecitationStylesResponse403,
        RecitationStylesResponse404,
        RecitationStylesResponse422,
        RecitationStylesResponse429,
        RecitationStylesResponse500,
        RecitationStylesResponse502,
        RecitationStylesResponse503,
        RecitationStylesResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RecitationStylesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RecitationStylesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RecitationStylesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RecitationStylesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RecitationStylesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RecitationStylesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RecitationStylesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RecitationStylesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RecitationStylesResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RecitationStylesResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RecitationStylesResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RecitationStylesResponse200,
        RecitationStylesResponse400,
        RecitationStylesResponse401,
        RecitationStylesResponse403,
        RecitationStylesResponse404,
        RecitationStylesResponse422,
        RecitationStylesResponse429,
        RecitationStylesResponse500,
        RecitationStylesResponse502,
        RecitationStylesResponse503,
        RecitationStylesResponse504,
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
) -> Response[
    Union[
        RecitationStylesResponse200,
        RecitationStylesResponse400,
        RecitationStylesResponse401,
        RecitationStylesResponse403,
        RecitationStylesResponse404,
        RecitationStylesResponse422,
        RecitationStylesResponse429,
        RecitationStylesResponse500,
        RecitationStylesResponse502,
        RecitationStylesResponse503,
        RecitationStylesResponse504,
    ]
]:
    """Recitation Styles

     Get the available recitation styles.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationStylesResponse200, RecitationStylesResponse400, RecitationStylesResponse401, RecitationStylesResponse403, RecitationStylesResponse404, RecitationStylesResponse422, RecitationStylesResponse429, RecitationStylesResponse500, RecitationStylesResponse502, RecitationStylesResponse503, RecitationStylesResponse504]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RecitationStylesResponse200,
        RecitationStylesResponse400,
        RecitationStylesResponse401,
        RecitationStylesResponse403,
        RecitationStylesResponse404,
        RecitationStylesResponse422,
        RecitationStylesResponse429,
        RecitationStylesResponse500,
        RecitationStylesResponse502,
        RecitationStylesResponse503,
        RecitationStylesResponse504,
    ]
]:
    """Recitation Styles

     Get the available recitation styles.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationStylesResponse200, RecitationStylesResponse400, RecitationStylesResponse401, RecitationStylesResponse403, RecitationStylesResponse404, RecitationStylesResponse422, RecitationStylesResponse429, RecitationStylesResponse500, RecitationStylesResponse502, RecitationStylesResponse503, RecitationStylesResponse504]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RecitationStylesResponse200,
        RecitationStylesResponse400,
        RecitationStylesResponse401,
        RecitationStylesResponse403,
        RecitationStylesResponse404,
        RecitationStylesResponse422,
        RecitationStylesResponse429,
        RecitationStylesResponse500,
        RecitationStylesResponse502,
        RecitationStylesResponse503,
        RecitationStylesResponse504,
    ]
]:
    """Recitation Styles

     Get the available recitation styles.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationStylesResponse200, RecitationStylesResponse400, RecitationStylesResponse401, RecitationStylesResponse403, RecitationStylesResponse404, RecitationStylesResponse422, RecitationStylesResponse429, RecitationStylesResponse500, RecitationStylesResponse502, RecitationStylesResponse503, RecitationStylesResponse504]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RecitationStylesResponse200,
        RecitationStylesResponse400,
        RecitationStylesResponse401,
        RecitationStylesResponse403,
        RecitationStylesResponse404,
        RecitationStylesResponse422,
        RecitationStylesResponse429,
        RecitationStylesResponse500,
        RecitationStylesResponse502,
        RecitationStylesResponse503,
        RecitationStylesResponse504,
    ]
]:
    """Recitation Styles

     Get the available recitation styles.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationStylesResponse200, RecitationStylesResponse400, RecitationStylesResponse401, RecitationStylesResponse403, RecitationStylesResponse404, RecitationStylesResponse422, RecitationStylesResponse429, RecitationStylesResponse500, RecitationStylesResponse502, RecitationStylesResponse503, RecitationStylesResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
