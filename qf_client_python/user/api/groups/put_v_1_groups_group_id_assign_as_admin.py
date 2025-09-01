from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.put_v1_groups_group_id_assign_as_admin_body import (
    PutV1GroupsGroupIdAssignAsAdminBody,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_200 import (
    PutV1GroupsGroupIdAssignAsAdminResponse200,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_400 import (
    PutV1GroupsGroupIdAssignAsAdminResponse400,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_401 import (
    PutV1GroupsGroupIdAssignAsAdminResponse401,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_403 import (
    PutV1GroupsGroupIdAssignAsAdminResponse403,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_404 import (
    PutV1GroupsGroupIdAssignAsAdminResponse404,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_422 import (
    PutV1GroupsGroupIdAssignAsAdminResponse422,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_429 import (
    PutV1GroupsGroupIdAssignAsAdminResponse429,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_500 import (
    PutV1GroupsGroupIdAssignAsAdminResponse500,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_502 import (
    PutV1GroupsGroupIdAssignAsAdminResponse502,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_503 import (
    PutV1GroupsGroupIdAssignAsAdminResponse503,
)
from ...models.put_v1_groups_group_id_assign_as_admin_response_504 import (
    PutV1GroupsGroupIdAssignAsAdminResponse504,
)
from ...types import Response


def _get_kwargs(
    group_id: str,
    *,
    body: PutV1GroupsGroupIdAssignAsAdminBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/groups/{group_id}/assignAsAdmin".format(
            group_id=group_id,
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
        PutV1GroupsGroupIdAssignAsAdminResponse200,
        PutV1GroupsGroupIdAssignAsAdminResponse400,
        PutV1GroupsGroupIdAssignAsAdminResponse401,
        PutV1GroupsGroupIdAssignAsAdminResponse403,
        PutV1GroupsGroupIdAssignAsAdminResponse404,
        PutV1GroupsGroupIdAssignAsAdminResponse422,
        PutV1GroupsGroupIdAssignAsAdminResponse429,
        PutV1GroupsGroupIdAssignAsAdminResponse500,
        PutV1GroupsGroupIdAssignAsAdminResponse502,
        PutV1GroupsGroupIdAssignAsAdminResponse503,
        PutV1GroupsGroupIdAssignAsAdminResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PutV1GroupsGroupIdAssignAsAdminResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = PutV1GroupsGroupIdAssignAsAdminResponse400.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = PutV1GroupsGroupIdAssignAsAdminResponse401.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = PutV1GroupsGroupIdAssignAsAdminResponse403.from_dict(
            response.json()
        )

        return response_403

    if response.status_code == 404:
        response_404 = PutV1GroupsGroupIdAssignAsAdminResponse404.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 422:
        response_422 = PutV1GroupsGroupIdAssignAsAdminResponse422.from_dict(
            response.json()
        )

        return response_422

    if response.status_code == 429:
        response_429 = PutV1GroupsGroupIdAssignAsAdminResponse429.from_dict(
            response.json()
        )

        return response_429

    if response.status_code == 500:
        response_500 = PutV1GroupsGroupIdAssignAsAdminResponse500.from_dict(
            response.json()
        )

        return response_500

    if response.status_code == 502:
        response_502 = PutV1GroupsGroupIdAssignAsAdminResponse502.from_dict(
            response.json()
        )

        return response_502

    if response.status_code == 503:
        response_503 = PutV1GroupsGroupIdAssignAsAdminResponse503.from_dict(
            response.json()
        )

        return response_503

    if response.status_code == 504:
        response_504 = PutV1GroupsGroupIdAssignAsAdminResponse504.from_dict(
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
        PutV1GroupsGroupIdAssignAsAdminResponse200,
        PutV1GroupsGroupIdAssignAsAdminResponse400,
        PutV1GroupsGroupIdAssignAsAdminResponse401,
        PutV1GroupsGroupIdAssignAsAdminResponse403,
        PutV1GroupsGroupIdAssignAsAdminResponse404,
        PutV1GroupsGroupIdAssignAsAdminResponse422,
        PutV1GroupsGroupIdAssignAsAdminResponse429,
        PutV1GroupsGroupIdAssignAsAdminResponse500,
        PutV1GroupsGroupIdAssignAsAdminResponse502,
        PutV1GroupsGroupIdAssignAsAdminResponse503,
        PutV1GroupsGroupIdAssignAsAdminResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GroupsGroupIdAssignAsAdminBody,
) -> Response[
    Union[
        PutV1GroupsGroupIdAssignAsAdminResponse200,
        PutV1GroupsGroupIdAssignAsAdminResponse400,
        PutV1GroupsGroupIdAssignAsAdminResponse401,
        PutV1GroupsGroupIdAssignAsAdminResponse403,
        PutV1GroupsGroupIdAssignAsAdminResponse404,
        PutV1GroupsGroupIdAssignAsAdminResponse422,
        PutV1GroupsGroupIdAssignAsAdminResponse429,
        PutV1GroupsGroupIdAssignAsAdminResponse500,
        PutV1GroupsGroupIdAssignAsAdminResponse502,
        PutV1GroupsGroupIdAssignAsAdminResponse503,
        PutV1GroupsGroupIdAssignAsAdminResponse504,
    ]
]:
    """Assign user as a group admin

     Assign user as a group admin.

    Args:
        group_id (str): The id of the group. Example: 1234.
        body (PutV1GroupsGroupIdAssignAsAdminBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1GroupsGroupIdAssignAsAdminResponse200, PutV1GroupsGroupIdAssignAsAdminResponse400, PutV1GroupsGroupIdAssignAsAdminResponse401, PutV1GroupsGroupIdAssignAsAdminResponse403, PutV1GroupsGroupIdAssignAsAdminResponse404, PutV1GroupsGroupIdAssignAsAdminResponse422, PutV1GroupsGroupIdAssignAsAdminResponse429, PutV1GroupsGroupIdAssignAsAdminResponse500, PutV1GroupsGroupIdAssignAsAdminResponse502, PutV1GroupsGroupIdAssignAsAdminResponse503, PutV1GroupsGroupIdAssignAsAdminResponse504]]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GroupsGroupIdAssignAsAdminBody,
) -> Optional[
    Union[
        PutV1GroupsGroupIdAssignAsAdminResponse200,
        PutV1GroupsGroupIdAssignAsAdminResponse400,
        PutV1GroupsGroupIdAssignAsAdminResponse401,
        PutV1GroupsGroupIdAssignAsAdminResponse403,
        PutV1GroupsGroupIdAssignAsAdminResponse404,
        PutV1GroupsGroupIdAssignAsAdminResponse422,
        PutV1GroupsGroupIdAssignAsAdminResponse429,
        PutV1GroupsGroupIdAssignAsAdminResponse500,
        PutV1GroupsGroupIdAssignAsAdminResponse502,
        PutV1GroupsGroupIdAssignAsAdminResponse503,
        PutV1GroupsGroupIdAssignAsAdminResponse504,
    ]
]:
    """Assign user as a group admin

     Assign user as a group admin.

    Args:
        group_id (str): The id of the group. Example: 1234.
        body (PutV1GroupsGroupIdAssignAsAdminBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1GroupsGroupIdAssignAsAdminResponse200, PutV1GroupsGroupIdAssignAsAdminResponse400, PutV1GroupsGroupIdAssignAsAdminResponse401, PutV1GroupsGroupIdAssignAsAdminResponse403, PutV1GroupsGroupIdAssignAsAdminResponse404, PutV1GroupsGroupIdAssignAsAdminResponse422, PutV1GroupsGroupIdAssignAsAdminResponse429, PutV1GroupsGroupIdAssignAsAdminResponse500, PutV1GroupsGroupIdAssignAsAdminResponse502, PutV1GroupsGroupIdAssignAsAdminResponse503, PutV1GroupsGroupIdAssignAsAdminResponse504]
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GroupsGroupIdAssignAsAdminBody,
) -> Response[
    Union[
        PutV1GroupsGroupIdAssignAsAdminResponse200,
        PutV1GroupsGroupIdAssignAsAdminResponse400,
        PutV1GroupsGroupIdAssignAsAdminResponse401,
        PutV1GroupsGroupIdAssignAsAdminResponse403,
        PutV1GroupsGroupIdAssignAsAdminResponse404,
        PutV1GroupsGroupIdAssignAsAdminResponse422,
        PutV1GroupsGroupIdAssignAsAdminResponse429,
        PutV1GroupsGroupIdAssignAsAdminResponse500,
        PutV1GroupsGroupIdAssignAsAdminResponse502,
        PutV1GroupsGroupIdAssignAsAdminResponse503,
        PutV1GroupsGroupIdAssignAsAdminResponse504,
    ]
]:
    """Assign user as a group admin

     Assign user as a group admin.

    Args:
        group_id (str): The id of the group. Example: 1234.
        body (PutV1GroupsGroupIdAssignAsAdminBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PutV1GroupsGroupIdAssignAsAdminResponse200, PutV1GroupsGroupIdAssignAsAdminResponse400, PutV1GroupsGroupIdAssignAsAdminResponse401, PutV1GroupsGroupIdAssignAsAdminResponse403, PutV1GroupsGroupIdAssignAsAdminResponse404, PutV1GroupsGroupIdAssignAsAdminResponse422, PutV1GroupsGroupIdAssignAsAdminResponse429, PutV1GroupsGroupIdAssignAsAdminResponse500, PutV1GroupsGroupIdAssignAsAdminResponse502, PutV1GroupsGroupIdAssignAsAdminResponse503, PutV1GroupsGroupIdAssignAsAdminResponse504]]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: PutV1GroupsGroupIdAssignAsAdminBody,
) -> Optional[
    Union[
        PutV1GroupsGroupIdAssignAsAdminResponse200,
        PutV1GroupsGroupIdAssignAsAdminResponse400,
        PutV1GroupsGroupIdAssignAsAdminResponse401,
        PutV1GroupsGroupIdAssignAsAdminResponse403,
        PutV1GroupsGroupIdAssignAsAdminResponse404,
        PutV1GroupsGroupIdAssignAsAdminResponse422,
        PutV1GroupsGroupIdAssignAsAdminResponse429,
        PutV1GroupsGroupIdAssignAsAdminResponse500,
        PutV1GroupsGroupIdAssignAsAdminResponse502,
        PutV1GroupsGroupIdAssignAsAdminResponse503,
        PutV1GroupsGroupIdAssignAsAdminResponse504,
    ]
]:
    """Assign user as a group admin

     Assign user as a group admin.

    Args:
        group_id (str): The id of the group. Example: 1234.
        body (PutV1GroupsGroupIdAssignAsAdminBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PutV1GroupsGroupIdAssignAsAdminResponse200, PutV1GroupsGroupIdAssignAsAdminResponse400, PutV1GroupsGroupIdAssignAsAdminResponse401, PutV1GroupsGroupIdAssignAsAdminResponse403, PutV1GroupsGroupIdAssignAsAdminResponse404, PutV1GroupsGroupIdAssignAsAdminResponse422, PutV1GroupsGroupIdAssignAsAdminResponse429, PutV1GroupsGroupIdAssignAsAdminResponse500, PutV1GroupsGroupIdAssignAsAdminResponse502, PutV1GroupsGroupIdAssignAsAdminResponse503, PutV1GroupsGroupIdAssignAsAdminResponse504]
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            body=body,
        )
    ).parsed
