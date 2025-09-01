from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ...client import AuthenticatedClient, Client
from ...models.search_response_default import SearchResponseDefault
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    q: Union[Unset, str] = UNSET,
    size: Union[Unset, float] = 20.0,
    page: Union[Unset, float] = 0.0,
    language: Union[Unset, str] = "en",
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["q"] = q

    params["size"] = size

    params["page"] = page

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/search",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> SearchResponseDefault:
    response_default = SearchResponseDefault.from_dict(response.json())

    return response_default


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[SearchResponseDefault]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    q: Union[Unset, str] = UNSET,
    size: Union[Unset, float] = 20.0,
    page: Union[Unset, float] = 0.0,
    language: Union[Unset, str] = "en",
) -> Response[SearchResponseDefault]:
    """
    Args:
        q (Union[Unset, str]):
        size (Union[Unset, float]):  Default: 20.0.
        page (Union[Unset, float]):  Default: 0.0.
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchResponseDefault]
    """

    kwargs = _get_kwargs(
        q=q,
        size=size,
        page=page,
        language=language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    q: Union[Unset, str] = UNSET,
    size: Union[Unset, float] = 20.0,
    page: Union[Unset, float] = 0.0,
    language: Union[Unset, str] = "en",
) -> Optional[SearchResponseDefault]:
    """
    Args:
        q (Union[Unset, str]):
        size (Union[Unset, float]):  Default: 20.0.
        page (Union[Unset, float]):  Default: 0.0.
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchResponseDefault
    """

    return sync_detailed(
        client=client,
        q=q,
        size=size,
        page=page,
        language=language,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    q: Union[Unset, str] = UNSET,
    size: Union[Unset, float] = 20.0,
    page: Union[Unset, float] = 0.0,
    language: Union[Unset, str] = "en",
) -> Response[SearchResponseDefault]:
    """
    Args:
        q (Union[Unset, str]):
        size (Union[Unset, float]):  Default: 20.0.
        page (Union[Unset, float]):  Default: 0.0.
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchResponseDefault]
    """

    kwargs = _get_kwargs(
        q=q,
        size=size,
        page=page,
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    q: Union[Unset, str] = UNSET,
    size: Union[Unset, float] = 20.0,
    page: Union[Unset, float] = 0.0,
    language: Union[Unset, str] = "en",
) -> Optional[SearchResponseDefault]:
    """
    Args:
        q (Union[Unset, str]):
        size (Union[Unset, float]):  Default: 20.0.
        page (Union[Unset, float]):  Default: 0.0.
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchResponseDefault
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            size=size,
            page=page,
            language=language,
        )
    ).parsed
