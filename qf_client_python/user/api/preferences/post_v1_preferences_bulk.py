from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_preferences_bulk_body import PostV1PreferencesBulkBody
from ...models.post_v1_preferences_bulk_mushaf_id import PostV1PreferencesBulkMushafId
from ...models.post_v1_preferences_bulk_response_200 import (
    PostV1PreferencesBulkResponse200,
)
from ...models.post_v1_preferences_bulk_response_400 import (
    PostV1PreferencesBulkResponse400,
)
from ...models.post_v1_preferences_bulk_response_401 import (
    PostV1PreferencesBulkResponse401,
)
from ...models.post_v1_preferences_bulk_response_403 import (
    PostV1PreferencesBulkResponse403,
)
from ...models.post_v1_preferences_bulk_response_404 import (
    PostV1PreferencesBulkResponse404,
)
from ...models.post_v1_preferences_bulk_response_422 import (
    PostV1PreferencesBulkResponse422,
)
from ...models.post_v1_preferences_bulk_response_429 import (
    PostV1PreferencesBulkResponse429,
)
from ...models.post_v1_preferences_bulk_response_500 import (
    PostV1PreferencesBulkResponse500,
)
from ...models.post_v1_preferences_bulk_response_502 import (
    PostV1PreferencesBulkResponse502,
)
from ...models.post_v1_preferences_bulk_response_503 import (
    PostV1PreferencesBulkResponse503,
)
from ...models.post_v1_preferences_bulk_response_504 import (
    PostV1PreferencesBulkResponse504,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: PostV1PreferencesBulkBody,
    mushaf_id: PostV1PreferencesBulkMushafId,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_mushaf_id = mushaf_id.value
    params["mushafId"] = json_mushaf_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/preferences/bulk",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1PreferencesBulkResponse200,
        PostV1PreferencesBulkResponse400,
        PostV1PreferencesBulkResponse401,
        PostV1PreferencesBulkResponse403,
        PostV1PreferencesBulkResponse404,
        PostV1PreferencesBulkResponse422,
        PostV1PreferencesBulkResponse429,
        PostV1PreferencesBulkResponse500,
        PostV1PreferencesBulkResponse502,
        PostV1PreferencesBulkResponse503,
        PostV1PreferencesBulkResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1PreferencesBulkResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1PreferencesBulkResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1PreferencesBulkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1PreferencesBulkResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1PreferencesBulkResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1PreferencesBulkResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1PreferencesBulkResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1PreferencesBulkResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1PreferencesBulkResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1PreferencesBulkResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1PreferencesBulkResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1PreferencesBulkResponse200,
        PostV1PreferencesBulkResponse400,
        PostV1PreferencesBulkResponse401,
        PostV1PreferencesBulkResponse403,
        PostV1PreferencesBulkResponse404,
        PostV1PreferencesBulkResponse422,
        PostV1PreferencesBulkResponse429,
        PostV1PreferencesBulkResponse500,
        PostV1PreferencesBulkResponse502,
        PostV1PreferencesBulkResponse503,
        PostV1PreferencesBulkResponse504,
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
    body: PostV1PreferencesBulkBody,
    mushaf_id: PostV1PreferencesBulkMushafId,
) -> Response[
    Union[
        PostV1PreferencesBulkResponse200,
        PostV1PreferencesBulkResponse400,
        PostV1PreferencesBulkResponse401,
        PostV1PreferencesBulkResponse403,
        PostV1PreferencesBulkResponse404,
        PostV1PreferencesBulkResponse422,
        PostV1PreferencesBulkResponse429,
        PostV1PreferencesBulkResponse500,
        PostV1PreferencesBulkResponse502,
        PostV1PreferencesBulkResponse503,
        PostV1PreferencesBulkResponse504,
    ]
]:
    """Bulk add or update preferences

     Add or update one or more user preferences groups like favorite Tafsirs and translations.

    Args:
        mushaf_id (PostV1PreferencesBulkMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (PostV1PreferencesBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1PreferencesBulkResponse200, PostV1PreferencesBulkResponse400, PostV1PreferencesBulkResponse401, PostV1PreferencesBulkResponse403, PostV1PreferencesBulkResponse404, PostV1PreferencesBulkResponse422, PostV1PreferencesBulkResponse429, PostV1PreferencesBulkResponse500, PostV1PreferencesBulkResponse502, PostV1PreferencesBulkResponse503, PostV1PreferencesBulkResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
        mushaf_id=mushaf_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1PreferencesBulkBody,
    mushaf_id: PostV1PreferencesBulkMushafId,
) -> Optional[
    Union[
        PostV1PreferencesBulkResponse200,
        PostV1PreferencesBulkResponse400,
        PostV1PreferencesBulkResponse401,
        PostV1PreferencesBulkResponse403,
        PostV1PreferencesBulkResponse404,
        PostV1PreferencesBulkResponse422,
        PostV1PreferencesBulkResponse429,
        PostV1PreferencesBulkResponse500,
        PostV1PreferencesBulkResponse502,
        PostV1PreferencesBulkResponse503,
        PostV1PreferencesBulkResponse504,
    ]
]:
    """Bulk add or update preferences

     Add or update one or more user preferences groups like favorite Tafsirs and translations.

    Args:
        mushaf_id (PostV1PreferencesBulkMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (PostV1PreferencesBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1PreferencesBulkResponse200, PostV1PreferencesBulkResponse400, PostV1PreferencesBulkResponse401, PostV1PreferencesBulkResponse403, PostV1PreferencesBulkResponse404, PostV1PreferencesBulkResponse422, PostV1PreferencesBulkResponse429, PostV1PreferencesBulkResponse500, PostV1PreferencesBulkResponse502, PostV1PreferencesBulkResponse503, PostV1PreferencesBulkResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
        mushaf_id=mushaf_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1PreferencesBulkBody,
    mushaf_id: PostV1PreferencesBulkMushafId,
) -> Response[
    Union[
        PostV1PreferencesBulkResponse200,
        PostV1PreferencesBulkResponse400,
        PostV1PreferencesBulkResponse401,
        PostV1PreferencesBulkResponse403,
        PostV1PreferencesBulkResponse404,
        PostV1PreferencesBulkResponse422,
        PostV1PreferencesBulkResponse429,
        PostV1PreferencesBulkResponse500,
        PostV1PreferencesBulkResponse502,
        PostV1PreferencesBulkResponse503,
        PostV1PreferencesBulkResponse504,
    ]
]:
    """Bulk add or update preferences

     Add or update one or more user preferences groups like favorite Tafsirs and translations.

    Args:
        mushaf_id (PostV1PreferencesBulkMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (PostV1PreferencesBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1PreferencesBulkResponse200, PostV1PreferencesBulkResponse400, PostV1PreferencesBulkResponse401, PostV1PreferencesBulkResponse403, PostV1PreferencesBulkResponse404, PostV1PreferencesBulkResponse422, PostV1PreferencesBulkResponse429, PostV1PreferencesBulkResponse500, PostV1PreferencesBulkResponse502, PostV1PreferencesBulkResponse503, PostV1PreferencesBulkResponse504]]
    """

    kwargs = _get_kwargs(
        body=body,
        mushaf_id=mushaf_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1PreferencesBulkBody,
    mushaf_id: PostV1PreferencesBulkMushafId,
) -> Optional[
    Union[
        PostV1PreferencesBulkResponse200,
        PostV1PreferencesBulkResponse400,
        PostV1PreferencesBulkResponse401,
        PostV1PreferencesBulkResponse403,
        PostV1PreferencesBulkResponse404,
        PostV1PreferencesBulkResponse422,
        PostV1PreferencesBulkResponse429,
        PostV1PreferencesBulkResponse500,
        PostV1PreferencesBulkResponse502,
        PostV1PreferencesBulkResponse503,
        PostV1PreferencesBulkResponse504,
    ]
]:
    """Bulk add or update preferences

     Add or update one or more user preferences groups like favorite Tafsirs and translations.

    Args:
        mushaf_id (PostV1PreferencesBulkMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (PostV1PreferencesBulkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1PreferencesBulkResponse200, PostV1PreferencesBulkResponse400, PostV1PreferencesBulkResponse401, PostV1PreferencesBulkResponse403, PostV1PreferencesBulkResponse404, PostV1PreferencesBulkResponse422, PostV1PreferencesBulkResponse429, PostV1PreferencesBulkResponse500, PostV1PreferencesBulkResponse502, PostV1PreferencesBulkResponse503, PostV1PreferencesBulkResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            mushaf_id=mushaf_id,
        )
    ).parsed
