from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.translations_response_200 import TranslationsResponse200
from ...models.translations_response_400 import TranslationsResponse400
from ...models.translations_response_401 import TranslationsResponse401
from ...models.translations_response_403 import TranslationsResponse403
from ...models.translations_response_404 import TranslationsResponse404
from ...models.translations_response_422 import TranslationsResponse422
from ...models.translations_response_429 import TranslationsResponse429
from ...models.translations_response_500 import TranslationsResponse500
from ...models.translations_response_502 import TranslationsResponse502
from ...models.translations_response_503 import TranslationsResponse503
from ...models.translations_response_504 import TranslationsResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    language: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/resources/translations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        TranslationsResponse200,
        TranslationsResponse400,
        TranslationsResponse401,
        TranslationsResponse403,
        TranslationsResponse404,
        TranslationsResponse422,
        TranslationsResponse429,
        TranslationsResponse500,
        TranslationsResponse502,
        TranslationsResponse503,
        TranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = TranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = TranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = TranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = TranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = TranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        TranslationsResponse200,
        TranslationsResponse400,
        TranslationsResponse401,
        TranslationsResponse403,
        TranslationsResponse404,
        TranslationsResponse422,
        TranslationsResponse429,
        TranslationsResponse500,
        TranslationsResponse502,
        TranslationsResponse503,
        TranslationsResponse504,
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
    language: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        TranslationsResponse200,
        TranslationsResponse400,
        TranslationsResponse401,
        TranslationsResponse403,
        TranslationsResponse404,
        TranslationsResponse422,
        TranslationsResponse429,
        TranslationsResponse500,
        TranslationsResponse502,
        TranslationsResponse503,
        TranslationsResponse504,
    ]
]:
    """Translations

     Get list of available translations. Use `language` query to get translated names of authors in
    specific language(e.g language=ur will send translation names in Urdu).

    For list of available language see [/resources/languages](/docs/content_apis_versioned/languages)
    endpoint.

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TranslationsResponse200, TranslationsResponse400, TranslationsResponse401, TranslationsResponse403, TranslationsResponse404, TranslationsResponse422, TranslationsResponse429, TranslationsResponse500, TranslationsResponse502, TranslationsResponse503, TranslationsResponse504]]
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
    language: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        TranslationsResponse200,
        TranslationsResponse400,
        TranslationsResponse401,
        TranslationsResponse403,
        TranslationsResponse404,
        TranslationsResponse422,
        TranslationsResponse429,
        TranslationsResponse500,
        TranslationsResponse502,
        TranslationsResponse503,
        TranslationsResponse504,
    ]
]:
    """Translations

     Get list of available translations. Use `language` query to get translated names of authors in
    specific language(e.g language=ur will send translation names in Urdu).

    For list of available language see [/resources/languages](/docs/content_apis_versioned/languages)
    endpoint.

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TranslationsResponse200, TranslationsResponse400, TranslationsResponse401, TranslationsResponse403, TranslationsResponse404, TranslationsResponse422, TranslationsResponse429, TranslationsResponse500, TranslationsResponse502, TranslationsResponse503, TranslationsResponse504]
    """

    return sync_detailed(
        client=client,
        language=language,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        TranslationsResponse200,
        TranslationsResponse400,
        TranslationsResponse401,
        TranslationsResponse403,
        TranslationsResponse404,
        TranslationsResponse422,
        TranslationsResponse429,
        TranslationsResponse500,
        TranslationsResponse502,
        TranslationsResponse503,
        TranslationsResponse504,
    ]
]:
    """Translations

     Get list of available translations. Use `language` query to get translated names of authors in
    specific language(e.g language=ur will send translation names in Urdu).

    For list of available language see [/resources/languages](/docs/content_apis_versioned/languages)
    endpoint.

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[TranslationsResponse200, TranslationsResponse400, TranslationsResponse401, TranslationsResponse403, TranslationsResponse404, TranslationsResponse422, TranslationsResponse429, TranslationsResponse500, TranslationsResponse502, TranslationsResponse503, TranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        TranslationsResponse200,
        TranslationsResponse400,
        TranslationsResponse401,
        TranslationsResponse403,
        TranslationsResponse404,
        TranslationsResponse422,
        TranslationsResponse429,
        TranslationsResponse500,
        TranslationsResponse502,
        TranslationsResponse503,
        TranslationsResponse504,
    ]
]:
    """Translations

     Get list of available translations. Use `language` query to get translated names of authors in
    specific language(e.g language=ur will send translation names in Urdu).

    For list of available language see [/resources/languages](/docs/content_apis_versioned/languages)
    endpoint.

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[TranslationsResponse200, TranslationsResponse400, TranslationsResponse401, TranslationsResponse403, TranslationsResponse404, TranslationsResponse422, TranslationsResponse429, TranslationsResponse500, TranslationsResponse502, TranslationsResponse503, TranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            language=language,
        )
    ).parsed
