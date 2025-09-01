from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recitations_recitation import RecitationsRecitation
from ...models.recitations_response_400 import RecitationsResponse400
from ...models.recitations_response_401 import RecitationsResponse401
from ...models.recitations_response_403 import RecitationsResponse403
from ...models.recitations_response_404 import RecitationsResponse404
from ...models.recitations_response_422 import RecitationsResponse422
from ...models.recitations_response_429 import RecitationsResponse429
from ...models.recitations_response_500 import RecitationsResponse500
from ...models.recitations_response_502 import RecitationsResponse502
from ...models.recitations_response_503 import RecitationsResponse503
from ...models.recitations_response_504 import RecitationsResponse504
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
        "url": "/resources/recitations",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RecitationsResponse400,
        RecitationsResponse401,
        RecitationsResponse403,
        RecitationsResponse404,
        RecitationsResponse422,
        RecitationsResponse429,
        RecitationsResponse500,
        RecitationsResponse502,
        RecitationsResponse503,
        RecitationsResponse504,
        list["RecitationsRecitation"],
    ]
]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RecitationsRecitation.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = RecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RecitationsResponse400,
        RecitationsResponse401,
        RecitationsResponse403,
        RecitationsResponse404,
        RecitationsResponse422,
        RecitationsResponse429,
        RecitationsResponse500,
        RecitationsResponse502,
        RecitationsResponse503,
        RecitationsResponse504,
        list["RecitationsRecitation"],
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
        RecitationsResponse400,
        RecitationsResponse401,
        RecitationsResponse403,
        RecitationsResponse404,
        RecitationsResponse422,
        RecitationsResponse429,
        RecitationsResponse500,
        RecitationsResponse502,
        RecitationsResponse503,
        RecitationsResponse504,
        list["RecitationsRecitation"],
    ]
]:
    """Recitations

     Get list of available Recitations.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationsResponse400, RecitationsResponse401, RecitationsResponse403, RecitationsResponse404, RecitationsResponse422, RecitationsResponse429, RecitationsResponse500, RecitationsResponse502, RecitationsResponse503, RecitationsResponse504, list['RecitationsRecitation']]]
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
        RecitationsResponse400,
        RecitationsResponse401,
        RecitationsResponse403,
        RecitationsResponse404,
        RecitationsResponse422,
        RecitationsResponse429,
        RecitationsResponse500,
        RecitationsResponse502,
        RecitationsResponse503,
        RecitationsResponse504,
        list["RecitationsRecitation"],
    ]
]:
    """Recitations

     Get list of available Recitations.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationsResponse400, RecitationsResponse401, RecitationsResponse403, RecitationsResponse404, RecitationsResponse422, RecitationsResponse429, RecitationsResponse500, RecitationsResponse502, RecitationsResponse503, RecitationsResponse504, list['RecitationsRecitation']]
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
        RecitationsResponse400,
        RecitationsResponse401,
        RecitationsResponse403,
        RecitationsResponse404,
        RecitationsResponse422,
        RecitationsResponse429,
        RecitationsResponse500,
        RecitationsResponse502,
        RecitationsResponse503,
        RecitationsResponse504,
        list["RecitationsRecitation"],
    ]
]:
    """Recitations

     Get list of available Recitations.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationsResponse400, RecitationsResponse401, RecitationsResponse403, RecitationsResponse404, RecitationsResponse422, RecitationsResponse429, RecitationsResponse500, RecitationsResponse502, RecitationsResponse503, RecitationsResponse504, list['RecitationsRecitation']]]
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
        RecitationsResponse400,
        RecitationsResponse401,
        RecitationsResponse403,
        RecitationsResponse404,
        RecitationsResponse422,
        RecitationsResponse429,
        RecitationsResponse500,
        RecitationsResponse502,
        RecitationsResponse503,
        RecitationsResponse504,
        list["RecitationsRecitation"],
    ]
]:
    """Recitations

     Get list of available Recitations.

    Args:
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationsResponse400, RecitationsResponse401, RecitationsResponse403, RecitationsResponse404, RecitationsResponse422, RecitationsResponse429, RecitationsResponse500, RecitationsResponse502, RecitationsResponse503, RecitationsResponse504, list['RecitationsRecitation']]
    """

    return (
        await asyncio_detailed(
            client=client,
            language=language,
        )
    ).parsed
