from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_notes_by_range_response_200 import GetV1NotesByRangeResponse200
from ...models.get_v1_notes_by_range_response_400 import GetV1NotesByRangeResponse400
from ...models.get_v1_notes_by_range_response_401 import GetV1NotesByRangeResponse401
from ...models.get_v1_notes_by_range_response_403 import GetV1NotesByRangeResponse403
from ...models.get_v1_notes_by_range_response_404 import GetV1NotesByRangeResponse404
from ...models.get_v1_notes_by_range_response_422 import GetV1NotesByRangeResponse422
from ...models.get_v1_notes_by_range_response_429 import GetV1NotesByRangeResponse429
from ...models.get_v1_notes_by_range_response_500 import GetV1NotesByRangeResponse500
from ...models.get_v1_notes_by_range_response_502 import GetV1NotesByRangeResponse502
from ...models.get_v1_notes_by_range_response_503 import GetV1NotesByRangeResponse503
from ...models.get_v1_notes_by_range_response_504 import GetV1NotesByRangeResponse504
from ...types import UNSET, Response


def _get_kwargs(
    *,
    from_: str,
    to: str,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/notes/by-range",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1NotesByRangeResponse200,
        GetV1NotesByRangeResponse400,
        GetV1NotesByRangeResponse401,
        GetV1NotesByRangeResponse403,
        GetV1NotesByRangeResponse404,
        GetV1NotesByRangeResponse422,
        GetV1NotesByRangeResponse429,
        GetV1NotesByRangeResponse500,
        GetV1NotesByRangeResponse502,
        GetV1NotesByRangeResponse503,
        GetV1NotesByRangeResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1NotesByRangeResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1NotesByRangeResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1NotesByRangeResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1NotesByRangeResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1NotesByRangeResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1NotesByRangeResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1NotesByRangeResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1NotesByRangeResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1NotesByRangeResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1NotesByRangeResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1NotesByRangeResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1NotesByRangeResponse200,
        GetV1NotesByRangeResponse400,
        GetV1NotesByRangeResponse401,
        GetV1NotesByRangeResponse403,
        GetV1NotesByRangeResponse404,
        GetV1NotesByRangeResponse422,
        GetV1NotesByRangeResponse429,
        GetV1NotesByRangeResponse500,
        GetV1NotesByRangeResponse502,
        GetV1NotesByRangeResponse503,
        GetV1NotesByRangeResponse504,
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
    from_: str,
    to: str,
) -> Response[
    Union[
        GetV1NotesByRangeResponse200,
        GetV1NotesByRangeResponse400,
        GetV1NotesByRangeResponse401,
        GetV1NotesByRangeResponse403,
        GetV1NotesByRangeResponse404,
        GetV1NotesByRangeResponse422,
        GetV1NotesByRangeResponse429,
        GetV1NotesByRangeResponse500,
        GetV1NotesByRangeResponse502,
        GetV1NotesByRangeResponse503,
        GetV1NotesByRangeResponse504,
    ]
]:
    """Get notes by verse range

     Retrieve notes by a range of verses.

    Args:
        from_ (str): The starting verse key of the range. Example: 2:12.
        to (str): The ending verse key of the range. Example: 2:18.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesByRangeResponse200, GetV1NotesByRangeResponse400, GetV1NotesByRangeResponse401, GetV1NotesByRangeResponse403, GetV1NotesByRangeResponse404, GetV1NotesByRangeResponse422, GetV1NotesByRangeResponse429, GetV1NotesByRangeResponse500, GetV1NotesByRangeResponse502, GetV1NotesByRangeResponse503, GetV1NotesByRangeResponse504]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: str,
    to: str,
) -> Optional[
    Union[
        GetV1NotesByRangeResponse200,
        GetV1NotesByRangeResponse400,
        GetV1NotesByRangeResponse401,
        GetV1NotesByRangeResponse403,
        GetV1NotesByRangeResponse404,
        GetV1NotesByRangeResponse422,
        GetV1NotesByRangeResponse429,
        GetV1NotesByRangeResponse500,
        GetV1NotesByRangeResponse502,
        GetV1NotesByRangeResponse503,
        GetV1NotesByRangeResponse504,
    ]
]:
    """Get notes by verse range

     Retrieve notes by a range of verses.

    Args:
        from_ (str): The starting verse key of the range. Example: 2:12.
        to (str): The ending verse key of the range. Example: 2:18.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesByRangeResponse200, GetV1NotesByRangeResponse400, GetV1NotesByRangeResponse401, GetV1NotesByRangeResponse403, GetV1NotesByRangeResponse404, GetV1NotesByRangeResponse422, GetV1NotesByRangeResponse429, GetV1NotesByRangeResponse500, GetV1NotesByRangeResponse502, GetV1NotesByRangeResponse503, GetV1NotesByRangeResponse504]
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: str,
    to: str,
) -> Response[
    Union[
        GetV1NotesByRangeResponse200,
        GetV1NotesByRangeResponse400,
        GetV1NotesByRangeResponse401,
        GetV1NotesByRangeResponse403,
        GetV1NotesByRangeResponse404,
        GetV1NotesByRangeResponse422,
        GetV1NotesByRangeResponse429,
        GetV1NotesByRangeResponse500,
        GetV1NotesByRangeResponse502,
        GetV1NotesByRangeResponse503,
        GetV1NotesByRangeResponse504,
    ]
]:
    """Get notes by verse range

     Retrieve notes by a range of verses.

    Args:
        from_ (str): The starting verse key of the range. Example: 2:12.
        to (str): The ending verse key of the range. Example: 2:18.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1NotesByRangeResponse200, GetV1NotesByRangeResponse400, GetV1NotesByRangeResponse401, GetV1NotesByRangeResponse403, GetV1NotesByRangeResponse404, GetV1NotesByRangeResponse422, GetV1NotesByRangeResponse429, GetV1NotesByRangeResponse500, GetV1NotesByRangeResponse502, GetV1NotesByRangeResponse503, GetV1NotesByRangeResponse504]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    from_: str,
    to: str,
) -> Optional[
    Union[
        GetV1NotesByRangeResponse200,
        GetV1NotesByRangeResponse400,
        GetV1NotesByRangeResponse401,
        GetV1NotesByRangeResponse403,
        GetV1NotesByRangeResponse404,
        GetV1NotesByRangeResponse422,
        GetV1NotesByRangeResponse429,
        GetV1NotesByRangeResponse500,
        GetV1NotesByRangeResponse502,
        GetV1NotesByRangeResponse503,
        GetV1NotesByRangeResponse504,
    ]
]:
    """Get notes by verse range

     Retrieve notes by a range of verses.

    Args:
        from_ (str): The starting verse key of the range. Example: 2:12.
        to (str): The ending verse key of the range. Example: 2:18.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1NotesByRangeResponse200, GetV1NotesByRangeResponse400, GetV1NotesByRangeResponse401, GetV1NotesByRangeResponse403, GetV1NotesByRangeResponse404, GetV1NotesByRangeResponse422, GetV1NotesByRangeResponse429, GetV1NotesByRangeResponse500, GetV1NotesByRangeResponse502, GetV1NotesByRangeResponse503, GetV1NotesByRangeResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
        )
    ).parsed
