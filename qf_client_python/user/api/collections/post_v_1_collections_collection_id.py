from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_collections_collection_id_body import (
    PostV1CollectionsCollectionIdBody,
)
from ...models.post_v1_collections_collection_id_response_200 import (
    PostV1CollectionsCollectionIdResponse200,
)
from ...models.post_v1_collections_collection_id_response_400 import (
    PostV1CollectionsCollectionIdResponse400,
)
from ...models.post_v1_collections_collection_id_response_401 import (
    PostV1CollectionsCollectionIdResponse401,
)
from ...models.post_v1_collections_collection_id_response_403 import (
    PostV1CollectionsCollectionIdResponse403,
)
from ...models.post_v1_collections_collection_id_response_404 import (
    PostV1CollectionsCollectionIdResponse404,
)
from ...models.post_v1_collections_collection_id_response_422 import (
    PostV1CollectionsCollectionIdResponse422,
)
from ...models.post_v1_collections_collection_id_response_429 import (
    PostV1CollectionsCollectionIdResponse429,
)
from ...models.post_v1_collections_collection_id_response_500 import (
    PostV1CollectionsCollectionIdResponse500,
)
from ...models.post_v1_collections_collection_id_response_502 import (
    PostV1CollectionsCollectionIdResponse502,
)
from ...models.post_v1_collections_collection_id_response_503 import (
    PostV1CollectionsCollectionIdResponse503,
)
from ...models.post_v1_collections_collection_id_response_504 import (
    PostV1CollectionsCollectionIdResponse504,
)
from ...types import Response


def _get_kwargs(
    collection_id: str,
    *,
    body: PostV1CollectionsCollectionIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/collections/{collection_id}".format(
            collection_id=collection_id,
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1CollectionsCollectionIdResponse200,
        PostV1CollectionsCollectionIdResponse400,
        PostV1CollectionsCollectionIdResponse401,
        PostV1CollectionsCollectionIdResponse403,
        PostV1CollectionsCollectionIdResponse404,
        PostV1CollectionsCollectionIdResponse422,
        PostV1CollectionsCollectionIdResponse429,
        PostV1CollectionsCollectionIdResponse500,
        PostV1CollectionsCollectionIdResponse502,
        PostV1CollectionsCollectionIdResponse503,
        PostV1CollectionsCollectionIdResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1CollectionsCollectionIdResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = PostV1CollectionsCollectionIdResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = PostV1CollectionsCollectionIdResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = PostV1CollectionsCollectionIdResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = PostV1CollectionsCollectionIdResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = PostV1CollectionsCollectionIdResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = PostV1CollectionsCollectionIdResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = PostV1CollectionsCollectionIdResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = PostV1CollectionsCollectionIdResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = PostV1CollectionsCollectionIdResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = PostV1CollectionsCollectionIdResponse504.from_dict(
            response.json()
        )

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1CollectionsCollectionIdResponse200,
        PostV1CollectionsCollectionIdResponse400,
        PostV1CollectionsCollectionIdResponse401,
        PostV1CollectionsCollectionIdResponse403,
        PostV1CollectionsCollectionIdResponse404,
        PostV1CollectionsCollectionIdResponse422,
        PostV1CollectionsCollectionIdResponse429,
        PostV1CollectionsCollectionIdResponse500,
        PostV1CollectionsCollectionIdResponse502,
        PostV1CollectionsCollectionIdResponse503,
        PostV1CollectionsCollectionIdResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1CollectionsCollectionIdBody,
) -> Response[
    Union[
        PostV1CollectionsCollectionIdResponse200,
        PostV1CollectionsCollectionIdResponse400,
        PostV1CollectionsCollectionIdResponse401,
        PostV1CollectionsCollectionIdResponse403,
        PostV1CollectionsCollectionIdResponse404,
        PostV1CollectionsCollectionIdResponse422,
        PostV1CollectionsCollectionIdResponse429,
        PostV1CollectionsCollectionIdResponse500,
        PostV1CollectionsCollectionIdResponse502,
        PostV1CollectionsCollectionIdResponse503,
        PostV1CollectionsCollectionIdResponse504,
    ]
]:
    """Update collection

     Update an existing collection.

    Args:
        collection_id (str): The Id of the collection to be updated.
        body (PostV1CollectionsCollectionIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1CollectionsCollectionIdResponse200, PostV1CollectionsCollectionIdResponse400, PostV1CollectionsCollectionIdResponse401, PostV1CollectionsCollectionIdResponse403, PostV1CollectionsCollectionIdResponse404, PostV1CollectionsCollectionIdResponse422, PostV1CollectionsCollectionIdResponse429, PostV1CollectionsCollectionIdResponse500, PostV1CollectionsCollectionIdResponse502, PostV1CollectionsCollectionIdResponse503, PostV1CollectionsCollectionIdResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1CollectionsCollectionIdBody,
) -> Optional[
    Union[
        PostV1CollectionsCollectionIdResponse200,
        PostV1CollectionsCollectionIdResponse400,
        PostV1CollectionsCollectionIdResponse401,
        PostV1CollectionsCollectionIdResponse403,
        PostV1CollectionsCollectionIdResponse404,
        PostV1CollectionsCollectionIdResponse422,
        PostV1CollectionsCollectionIdResponse429,
        PostV1CollectionsCollectionIdResponse500,
        PostV1CollectionsCollectionIdResponse502,
        PostV1CollectionsCollectionIdResponse503,
        PostV1CollectionsCollectionIdResponse504,
    ]
]:
    """Update collection

     Update an existing collection.

    Args:
        collection_id (str): The Id of the collection to be updated.
        body (PostV1CollectionsCollectionIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1CollectionsCollectionIdResponse200, PostV1CollectionsCollectionIdResponse400, PostV1CollectionsCollectionIdResponse401, PostV1CollectionsCollectionIdResponse403, PostV1CollectionsCollectionIdResponse404, PostV1CollectionsCollectionIdResponse422, PostV1CollectionsCollectionIdResponse429, PostV1CollectionsCollectionIdResponse500, PostV1CollectionsCollectionIdResponse502, PostV1CollectionsCollectionIdResponse503, PostV1CollectionsCollectionIdResponse504]
    """

    return sync_detailed(
        collection_id=collection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1CollectionsCollectionIdBody,
) -> Response[
    Union[
        PostV1CollectionsCollectionIdResponse200,
        PostV1CollectionsCollectionIdResponse400,
        PostV1CollectionsCollectionIdResponse401,
        PostV1CollectionsCollectionIdResponse403,
        PostV1CollectionsCollectionIdResponse404,
        PostV1CollectionsCollectionIdResponse422,
        PostV1CollectionsCollectionIdResponse429,
        PostV1CollectionsCollectionIdResponse500,
        PostV1CollectionsCollectionIdResponse502,
        PostV1CollectionsCollectionIdResponse503,
        PostV1CollectionsCollectionIdResponse504,
    ]
]:
    """Update collection

     Update an existing collection.

    Args:
        collection_id (str): The Id of the collection to be updated.
        body (PostV1CollectionsCollectionIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1CollectionsCollectionIdResponse200, PostV1CollectionsCollectionIdResponse400, PostV1CollectionsCollectionIdResponse401, PostV1CollectionsCollectionIdResponse403, PostV1CollectionsCollectionIdResponse404, PostV1CollectionsCollectionIdResponse422, PostV1CollectionsCollectionIdResponse429, PostV1CollectionsCollectionIdResponse500, PostV1CollectionsCollectionIdResponse502, PostV1CollectionsCollectionIdResponse503, PostV1CollectionsCollectionIdResponse504]]
    """

    kwargs = _get_kwargs(
        collection_id=collection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    collection_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PostV1CollectionsCollectionIdBody,
) -> Optional[
    Union[
        PostV1CollectionsCollectionIdResponse200,
        PostV1CollectionsCollectionIdResponse400,
        PostV1CollectionsCollectionIdResponse401,
        PostV1CollectionsCollectionIdResponse403,
        PostV1CollectionsCollectionIdResponse404,
        PostV1CollectionsCollectionIdResponse422,
        PostV1CollectionsCollectionIdResponse429,
        PostV1CollectionsCollectionIdResponse500,
        PostV1CollectionsCollectionIdResponse502,
        PostV1CollectionsCollectionIdResponse503,
        PostV1CollectionsCollectionIdResponse504,
    ]
]:
    """Update collection

     Update an existing collection.

    Args:
        collection_id (str): The Id of the collection to be updated.
        body (PostV1CollectionsCollectionIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1CollectionsCollectionIdResponse200, PostV1CollectionsCollectionIdResponse400, PostV1CollectionsCollectionIdResponse401, PostV1CollectionsCollectionIdResponse403, PostV1CollectionsCollectionIdResponse404, PostV1CollectionsCollectionIdResponse422, PostV1CollectionsCollectionIdResponse429, PostV1CollectionsCollectionIdResponse500, PostV1CollectionsCollectionIdResponse502, PostV1CollectionsCollectionIdResponse503, PostV1CollectionsCollectionIdResponse504]
    """

    return (
        await asyncio_detailed(
            collection_id=collection_id,
            client=client,
            body=body,
        )
    ).parsed
