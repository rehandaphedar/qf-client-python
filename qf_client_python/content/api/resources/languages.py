from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.languages_language import LanguagesLanguage
from ...models.languages_response_400 import LanguagesResponse400
from ...models.languages_response_401 import LanguagesResponse401
from ...models.languages_response_403 import LanguagesResponse403
from ...models.languages_response_404 import LanguagesResponse404
from ...models.languages_response_422 import LanguagesResponse422
from ...models.languages_response_429 import LanguagesResponse429
from ...models.languages_response_500 import LanguagesResponse500
from ...models.languages_response_502 import LanguagesResponse502
from ...models.languages_response_503 import LanguagesResponse503
from ...models.languages_response_504 import LanguagesResponse504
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
        "url": "/resources/languages",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        LanguagesResponse400,
        LanguagesResponse401,
        LanguagesResponse403,
        LanguagesResponse404,
        LanguagesResponse422,
        LanguagesResponse429,
        LanguagesResponse500,
        LanguagesResponse502,
        LanguagesResponse503,
        LanguagesResponse504,
        list["LanguagesLanguage"],
    ]
]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = LanguagesLanguage.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = LanguagesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = LanguagesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = LanguagesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = LanguagesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = LanguagesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = LanguagesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = LanguagesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = LanguagesResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = LanguagesResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = LanguagesResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        LanguagesResponse400,
        LanguagesResponse401,
        LanguagesResponse403,
        LanguagesResponse404,
        LanguagesResponse422,
        LanguagesResponse429,
        LanguagesResponse500,
        LanguagesResponse502,
        LanguagesResponse503,
        LanguagesResponse504,
        list["LanguagesLanguage"],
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
        LanguagesResponse400,
        LanguagesResponse401,
        LanguagesResponse403,
        LanguagesResponse404,
        LanguagesResponse422,
        LanguagesResponse429,
        LanguagesResponse500,
        LanguagesResponse502,
        LanguagesResponse503,
        LanguagesResponse504,
        list["LanguagesLanguage"],
    ]
]:
    """Languages

     Get all languages. You can get translated names of languages in specific language using `language`
    query parameter. For example

      ```
      /resources/languages?language=ur
      ```

    will return language names translated into Urdu

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[LanguagesResponse400, LanguagesResponse401, LanguagesResponse403, LanguagesResponse404, LanguagesResponse422, LanguagesResponse429, LanguagesResponse500, LanguagesResponse502, LanguagesResponse503, LanguagesResponse504, list['LanguagesLanguage']]]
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
        LanguagesResponse400,
        LanguagesResponse401,
        LanguagesResponse403,
        LanguagesResponse404,
        LanguagesResponse422,
        LanguagesResponse429,
        LanguagesResponse500,
        LanguagesResponse502,
        LanguagesResponse503,
        LanguagesResponse504,
        list["LanguagesLanguage"],
    ]
]:
    """Languages

     Get all languages. You can get translated names of languages in specific language using `language`
    query parameter. For example

      ```
      /resources/languages?language=ur
      ```

    will return language names translated into Urdu

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[LanguagesResponse400, LanguagesResponse401, LanguagesResponse403, LanguagesResponse404, LanguagesResponse422, LanguagesResponse429, LanguagesResponse500, LanguagesResponse502, LanguagesResponse503, LanguagesResponse504, list['LanguagesLanguage']]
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
        LanguagesResponse400,
        LanguagesResponse401,
        LanguagesResponse403,
        LanguagesResponse404,
        LanguagesResponse422,
        LanguagesResponse429,
        LanguagesResponse500,
        LanguagesResponse502,
        LanguagesResponse503,
        LanguagesResponse504,
        list["LanguagesLanguage"],
    ]
]:
    """Languages

     Get all languages. You can get translated names of languages in specific language using `language`
    query parameter. For example

      ```
      /resources/languages?language=ur
      ```

    will return language names translated into Urdu

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[LanguagesResponse400, LanguagesResponse401, LanguagesResponse403, LanguagesResponse404, LanguagesResponse422, LanguagesResponse429, LanguagesResponse500, LanguagesResponse502, LanguagesResponse503, LanguagesResponse504, list['LanguagesLanguage']]]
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
        LanguagesResponse400,
        LanguagesResponse401,
        LanguagesResponse403,
        LanguagesResponse404,
        LanguagesResponse422,
        LanguagesResponse429,
        LanguagesResponse500,
        LanguagesResponse502,
        LanguagesResponse503,
        LanguagesResponse504,
        list["LanguagesLanguage"],
    ]
]:
    """Languages

     Get all languages. You can get translated names of languages in specific language using `language`
    query parameter. For example

      ```
      /resources/languages?language=ur
      ```

    will return language names translated into Urdu

    Args:
        language (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[LanguagesResponse400, LanguagesResponse401, LanguagesResponse403, LanguagesResponse404, LanguagesResponse422, LanguagesResponse429, LanguagesResponse500, LanguagesResponse502, LanguagesResponse503, LanguagesResponse504, list['LanguagesLanguage']]
    """

    return (
        await asyncio_detailed(
            client=client,
            language=language,
        )
    ).parsed
