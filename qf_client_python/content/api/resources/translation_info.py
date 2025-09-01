from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.translation_info_response_200 import TranslationInfoResponse200
from ...models.translation_info_response_400 import TranslationInfoResponse400
from ...models.translation_info_response_401 import TranslationInfoResponse401
from ...models.translation_info_response_403 import TranslationInfoResponse403
from ...models.translation_info_response_404 import TranslationInfoResponse404
from ...models.translation_info_response_422 import TranslationInfoResponse422
from ...models.translation_info_response_429 import TranslationInfoResponse429
from ...models.translation_info_response_500 import TranslationInfoResponse500
from ...models.translation_info_response_502 import TranslationInfoResponse502
from ...models.translation_info_response_503 import TranslationInfoResponse503
from ...models.translation_info_response_504 import TranslationInfoResponse504
from ...types import Response


def _get_kwargs(
    translation_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/translations/{translation_id}/info".format(
            translation_id=translation_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        TranslationInfoResponse200,
        TranslationInfoResponse400,
        TranslationInfoResponse401,
        TranslationInfoResponse403,
        TranslationInfoResponse404,
        TranslationInfoResponse422,
        TranslationInfoResponse429,
        TranslationInfoResponse500,
        TranslationInfoResponse502,
        TranslationInfoResponse503,
        TranslationInfoResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = TranslationInfoResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TranslationInfoResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TranslationInfoResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = TranslationInfoResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TranslationInfoResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TranslationInfoResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TranslationInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TranslationInfoResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = TranslationInfoResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = TranslationInfoResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = TranslationInfoResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        TranslationInfoResponse200,
        TranslationInfoResponse400,
        TranslationInfoResponse401,
        TranslationInfoResponse403,
        TranslationInfoResponse404,
        TranslationInfoResponse422,
        TranslationInfoResponse429,
        TranslationInfoResponse500,
        TranslationInfoResponse502,
        TranslationInfoResponse503,
        TranslationInfoResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    translation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        TranslationInfoResponse200,
        TranslationInfoResponse400,
        TranslationInfoResponse401,
        TranslationInfoResponse403,
        TranslationInfoResponse404,
        TranslationInfoResponse422,
        TranslationInfoResponse429,
        TranslationInfoResponse500,
        TranslationInfoResponse502,
        TranslationInfoResponse503,
        TranslationInfoResponse504,
    ]
]:
    """Translation Info

     Get information of a specific translation. Could include detail about the author, publishing date
    and publisher etc.

    Args:
        translation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TranslationInfoResponse200, TranslationInfoResponse400, TranslationInfoResponse401, TranslationInfoResponse403, TranslationInfoResponse404, TranslationInfoResponse422, TranslationInfoResponse429, TranslationInfoResponse500, TranslationInfoResponse502, TranslationInfoResponse503, TranslationInfoResponse504]]
    """

    kwargs = _get_kwargs(
        translation_id=translation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    translation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        TranslationInfoResponse200,
        TranslationInfoResponse400,
        TranslationInfoResponse401,
        TranslationInfoResponse403,
        TranslationInfoResponse404,
        TranslationInfoResponse422,
        TranslationInfoResponse429,
        TranslationInfoResponse500,
        TranslationInfoResponse502,
        TranslationInfoResponse503,
        TranslationInfoResponse504,
    ]
]:
    """Translation Info

     Get information of a specific translation. Could include detail about the author, publishing date
    and publisher etc.

    Args:
        translation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TranslationInfoResponse200, TranslationInfoResponse400, TranslationInfoResponse401, TranslationInfoResponse403, TranslationInfoResponse404, TranslationInfoResponse422, TranslationInfoResponse429, TranslationInfoResponse500, TranslationInfoResponse502, TranslationInfoResponse503, TranslationInfoResponse504]
    """

    return sync_detailed(
        translation_id=translation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    translation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        TranslationInfoResponse200,
        TranslationInfoResponse400,
        TranslationInfoResponse401,
        TranslationInfoResponse403,
        TranslationInfoResponse404,
        TranslationInfoResponse422,
        TranslationInfoResponse429,
        TranslationInfoResponse500,
        TranslationInfoResponse502,
        TranslationInfoResponse503,
        TranslationInfoResponse504,
    ]
]:
    """Translation Info

     Get information of a specific translation. Could include detail about the author, publishing date
    and publisher etc.

    Args:
        translation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TranslationInfoResponse200, TranslationInfoResponse400, TranslationInfoResponse401, TranslationInfoResponse403, TranslationInfoResponse404, TranslationInfoResponse422, TranslationInfoResponse429, TranslationInfoResponse500, TranslationInfoResponse502, TranslationInfoResponse503, TranslationInfoResponse504]]
    """

    kwargs = _get_kwargs(
        translation_id=translation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    translation_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        TranslationInfoResponse200,
        TranslationInfoResponse400,
        TranslationInfoResponse401,
        TranslationInfoResponse403,
        TranslationInfoResponse404,
        TranslationInfoResponse422,
        TranslationInfoResponse429,
        TranslationInfoResponse500,
        TranslationInfoResponse502,
        TranslationInfoResponse503,
        TranslationInfoResponse504,
    ]
]:
    """Translation Info

     Get information of a specific translation. Could include detail about the author, publishing date
    and publisher etc.

    Args:
        translation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TranslationInfoResponse200, TranslationInfoResponse400, TranslationInfoResponse401, TranslationInfoResponse403, TranslationInfoResponse404, TranslationInfoResponse422, TranslationInfoResponse429, TranslationInfoResponse500, TranslationInfoResponse502, TranslationInfoResponse503, TranslationInfoResponse504]
    """

    return (
        await asyncio_detailed(
            translation_id=translation_id,
            client=client,
        )
    ).parsed
