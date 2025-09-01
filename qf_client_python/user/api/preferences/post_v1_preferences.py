from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_v1_preferences_body_type_0 import PostV1PreferencesBodyType0
from ...models.post_v1_preferences_body_type_1 import PostV1PreferencesBodyType1
from ...models.post_v1_preferences_body_type_2 import PostV1PreferencesBodyType2
from ...models.post_v1_preferences_body_type_3 import PostV1PreferencesBodyType3
from ...models.post_v1_preferences_body_type_4 import PostV1PreferencesBodyType4
from ...models.post_v1_preferences_body_type_5 import PostV1PreferencesBodyType5
from ...models.post_v1_preferences_body_type_6 import PostV1PreferencesBodyType6
from ...models.post_v1_preferences_body_type_7 import PostV1PreferencesBodyType7
from ...models.post_v1_preferences_body_type_8 import PostV1PreferencesBodyType8
from ...models.post_v1_preferences_body_type_9 import PostV1PreferencesBodyType9
from ...models.post_v1_preferences_body_type_10 import PostV1PreferencesBodyType10
from ...models.post_v1_preferences_body_type_11 import PostV1PreferencesBodyType11
from ...models.post_v1_preferences_body_type_12 import PostV1PreferencesBodyType12
from ...models.post_v1_preferences_body_type_13 import PostV1PreferencesBodyType13
from ...models.post_v1_preferences_body_type_14 import PostV1PreferencesBodyType14
from ...models.post_v1_preferences_body_type_15 import PostV1PreferencesBodyType15
from ...models.post_v1_preferences_body_type_16 import PostV1PreferencesBodyType16
from ...models.post_v1_preferences_body_type_17 import PostV1PreferencesBodyType17
from ...models.post_v1_preferences_body_type_18 import PostV1PreferencesBodyType18
from ...models.post_v1_preferences_body_type_19 import PostV1PreferencesBodyType19
from ...models.post_v1_preferences_body_type_20 import PostV1PreferencesBodyType20
from ...models.post_v1_preferences_body_type_21 import PostV1PreferencesBodyType21
from ...models.post_v1_preferences_mushaf_id import PostV1PreferencesMushafId
from ...models.post_v1_preferences_response_200 import PostV1PreferencesResponse200
from ...models.post_v1_preferences_response_400 import PostV1PreferencesResponse400
from ...models.post_v1_preferences_response_401 import PostV1PreferencesResponse401
from ...models.post_v1_preferences_response_403 import PostV1PreferencesResponse403
from ...models.post_v1_preferences_response_404 import PostV1PreferencesResponse404
from ...models.post_v1_preferences_response_422 import PostV1PreferencesResponse422
from ...models.post_v1_preferences_response_429 import PostV1PreferencesResponse429
from ...models.post_v1_preferences_response_500 import PostV1PreferencesResponse500
from ...models.post_v1_preferences_response_502 import PostV1PreferencesResponse502
from ...models.post_v1_preferences_response_503 import PostV1PreferencesResponse503
from ...models.post_v1_preferences_response_504 import PostV1PreferencesResponse504
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: Union[
        "PostV1PreferencesBodyType0",
        "PostV1PreferencesBodyType1",
        "PostV1PreferencesBodyType10",
        "PostV1PreferencesBodyType11",
        "PostV1PreferencesBodyType12",
        "PostV1PreferencesBodyType13",
        "PostV1PreferencesBodyType14",
        "PostV1PreferencesBodyType15",
        "PostV1PreferencesBodyType16",
        "PostV1PreferencesBodyType17",
        "PostV1PreferencesBodyType18",
        "PostV1PreferencesBodyType19",
        "PostV1PreferencesBodyType2",
        "PostV1PreferencesBodyType20",
        "PostV1PreferencesBodyType21",
        "PostV1PreferencesBodyType3",
        "PostV1PreferencesBodyType4",
        "PostV1PreferencesBodyType5",
        "PostV1PreferencesBodyType6",
        "PostV1PreferencesBodyType7",
        "PostV1PreferencesBodyType8",
        "PostV1PreferencesBodyType9",
    ],
    mushaf_id: PostV1PreferencesMushafId,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_mushaf_id = mushaf_id.value
    params["mushafId"] = json_mushaf_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/preferences/",
        "params": params,
    }

    _kwargs["json"]: dict[str, Any]
    if isinstance(body, PostV1PreferencesBodyType0):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType1):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType2):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType3):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType4):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType5):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType6):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType7):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType8):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType9):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType10):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType11):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType12):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType13):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType14):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType15):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType16):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType17):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType18):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType19):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, PostV1PreferencesBodyType20):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        PostV1PreferencesResponse200,
        PostV1PreferencesResponse400,
        PostV1PreferencesResponse401,
        PostV1PreferencesResponse403,
        PostV1PreferencesResponse404,
        PostV1PreferencesResponse422,
        PostV1PreferencesResponse429,
        PostV1PreferencesResponse500,
        PostV1PreferencesResponse502,
        PostV1PreferencesResponse503,
        PostV1PreferencesResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = PostV1PreferencesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostV1PreferencesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = PostV1PreferencesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = PostV1PreferencesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PostV1PreferencesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = PostV1PreferencesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = PostV1PreferencesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = PostV1PreferencesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = PostV1PreferencesResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = PostV1PreferencesResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = PostV1PreferencesResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        PostV1PreferencesResponse200,
        PostV1PreferencesResponse400,
        PostV1PreferencesResponse401,
        PostV1PreferencesResponse403,
        PostV1PreferencesResponse404,
        PostV1PreferencesResponse422,
        PostV1PreferencesResponse429,
        PostV1PreferencesResponse500,
        PostV1PreferencesResponse502,
        PostV1PreferencesResponse503,
        PostV1PreferencesResponse504,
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
    body: Union[
        "PostV1PreferencesBodyType0",
        "PostV1PreferencesBodyType1",
        "PostV1PreferencesBodyType10",
        "PostV1PreferencesBodyType11",
        "PostV1PreferencesBodyType12",
        "PostV1PreferencesBodyType13",
        "PostV1PreferencesBodyType14",
        "PostV1PreferencesBodyType15",
        "PostV1PreferencesBodyType16",
        "PostV1PreferencesBodyType17",
        "PostV1PreferencesBodyType18",
        "PostV1PreferencesBodyType19",
        "PostV1PreferencesBodyType2",
        "PostV1PreferencesBodyType20",
        "PostV1PreferencesBodyType21",
        "PostV1PreferencesBodyType3",
        "PostV1PreferencesBodyType4",
        "PostV1PreferencesBodyType5",
        "PostV1PreferencesBodyType6",
        "PostV1PreferencesBodyType7",
        "PostV1PreferencesBodyType8",
        "PostV1PreferencesBodyType9",
    ],
    mushaf_id: PostV1PreferencesMushafId,
) -> Response[
    Union[
        PostV1PreferencesResponse200,
        PostV1PreferencesResponse400,
        PostV1PreferencesResponse401,
        PostV1PreferencesResponse403,
        PostV1PreferencesResponse404,
        PostV1PreferencesResponse422,
        PostV1PreferencesResponse429,
        PostV1PreferencesResponse500,
        PostV1PreferencesResponse502,
        PostV1PreferencesResponse503,
        PostV1PreferencesResponse504,
    ]
]:
    """Add or update preference

     Add or update one user preferences group like favorite Tafsirs or translations.

    Args:
        mushaf_id (PostV1PreferencesMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (Union['PostV1PreferencesBodyType0', 'PostV1PreferencesBodyType1',
            'PostV1PreferencesBodyType10', 'PostV1PreferencesBodyType11',
            'PostV1PreferencesBodyType12', 'PostV1PreferencesBodyType13',
            'PostV1PreferencesBodyType14', 'PostV1PreferencesBodyType15',
            'PostV1PreferencesBodyType16', 'PostV1PreferencesBodyType17',
            'PostV1PreferencesBodyType18', 'PostV1PreferencesBodyType19',
            'PostV1PreferencesBodyType2', 'PostV1PreferencesBodyType20',
            'PostV1PreferencesBodyType21', 'PostV1PreferencesBodyType3', 'PostV1PreferencesBodyType4',
            'PostV1PreferencesBodyType5', 'PostV1PreferencesBodyType6', 'PostV1PreferencesBodyType7',
            'PostV1PreferencesBodyType8', 'PostV1PreferencesBodyType9']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1PreferencesResponse200, PostV1PreferencesResponse400, PostV1PreferencesResponse401, PostV1PreferencesResponse403, PostV1PreferencesResponse404, PostV1PreferencesResponse422, PostV1PreferencesResponse429, PostV1PreferencesResponse500, PostV1PreferencesResponse502, PostV1PreferencesResponse503, PostV1PreferencesResponse504]]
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
    body: Union[
        "PostV1PreferencesBodyType0",
        "PostV1PreferencesBodyType1",
        "PostV1PreferencesBodyType10",
        "PostV1PreferencesBodyType11",
        "PostV1PreferencesBodyType12",
        "PostV1PreferencesBodyType13",
        "PostV1PreferencesBodyType14",
        "PostV1PreferencesBodyType15",
        "PostV1PreferencesBodyType16",
        "PostV1PreferencesBodyType17",
        "PostV1PreferencesBodyType18",
        "PostV1PreferencesBodyType19",
        "PostV1PreferencesBodyType2",
        "PostV1PreferencesBodyType20",
        "PostV1PreferencesBodyType21",
        "PostV1PreferencesBodyType3",
        "PostV1PreferencesBodyType4",
        "PostV1PreferencesBodyType5",
        "PostV1PreferencesBodyType6",
        "PostV1PreferencesBodyType7",
        "PostV1PreferencesBodyType8",
        "PostV1PreferencesBodyType9",
    ],
    mushaf_id: PostV1PreferencesMushafId,
) -> Optional[
    Union[
        PostV1PreferencesResponse200,
        PostV1PreferencesResponse400,
        PostV1PreferencesResponse401,
        PostV1PreferencesResponse403,
        PostV1PreferencesResponse404,
        PostV1PreferencesResponse422,
        PostV1PreferencesResponse429,
        PostV1PreferencesResponse500,
        PostV1PreferencesResponse502,
        PostV1PreferencesResponse503,
        PostV1PreferencesResponse504,
    ]
]:
    """Add or update preference

     Add or update one user preferences group like favorite Tafsirs or translations.

    Args:
        mushaf_id (PostV1PreferencesMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (Union['PostV1PreferencesBodyType0', 'PostV1PreferencesBodyType1',
            'PostV1PreferencesBodyType10', 'PostV1PreferencesBodyType11',
            'PostV1PreferencesBodyType12', 'PostV1PreferencesBodyType13',
            'PostV1PreferencesBodyType14', 'PostV1PreferencesBodyType15',
            'PostV1PreferencesBodyType16', 'PostV1PreferencesBodyType17',
            'PostV1PreferencesBodyType18', 'PostV1PreferencesBodyType19',
            'PostV1PreferencesBodyType2', 'PostV1PreferencesBodyType20',
            'PostV1PreferencesBodyType21', 'PostV1PreferencesBodyType3', 'PostV1PreferencesBodyType4',
            'PostV1PreferencesBodyType5', 'PostV1PreferencesBodyType6', 'PostV1PreferencesBodyType7',
            'PostV1PreferencesBodyType8', 'PostV1PreferencesBodyType9']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1PreferencesResponse200, PostV1PreferencesResponse400, PostV1PreferencesResponse401, PostV1PreferencesResponse403, PostV1PreferencesResponse404, PostV1PreferencesResponse422, PostV1PreferencesResponse429, PostV1PreferencesResponse500, PostV1PreferencesResponse502, PostV1PreferencesResponse503, PostV1PreferencesResponse504]
    """

    return sync_detailed(
        client=client,
        body=body,
        mushaf_id=mushaf_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: Union[
        "PostV1PreferencesBodyType0",
        "PostV1PreferencesBodyType1",
        "PostV1PreferencesBodyType10",
        "PostV1PreferencesBodyType11",
        "PostV1PreferencesBodyType12",
        "PostV1PreferencesBodyType13",
        "PostV1PreferencesBodyType14",
        "PostV1PreferencesBodyType15",
        "PostV1PreferencesBodyType16",
        "PostV1PreferencesBodyType17",
        "PostV1PreferencesBodyType18",
        "PostV1PreferencesBodyType19",
        "PostV1PreferencesBodyType2",
        "PostV1PreferencesBodyType20",
        "PostV1PreferencesBodyType21",
        "PostV1PreferencesBodyType3",
        "PostV1PreferencesBodyType4",
        "PostV1PreferencesBodyType5",
        "PostV1PreferencesBodyType6",
        "PostV1PreferencesBodyType7",
        "PostV1PreferencesBodyType8",
        "PostV1PreferencesBodyType9",
    ],
    mushaf_id: PostV1PreferencesMushafId,
) -> Response[
    Union[
        PostV1PreferencesResponse200,
        PostV1PreferencesResponse400,
        PostV1PreferencesResponse401,
        PostV1PreferencesResponse403,
        PostV1PreferencesResponse404,
        PostV1PreferencesResponse422,
        PostV1PreferencesResponse429,
        PostV1PreferencesResponse500,
        PostV1PreferencesResponse502,
        PostV1PreferencesResponse503,
        PostV1PreferencesResponse504,
    ]
]:
    """Add or update preference

     Add or update one user preferences group like favorite Tafsirs or translations.

    Args:
        mushaf_id (PostV1PreferencesMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (Union['PostV1PreferencesBodyType0', 'PostV1PreferencesBodyType1',
            'PostV1PreferencesBodyType10', 'PostV1PreferencesBodyType11',
            'PostV1PreferencesBodyType12', 'PostV1PreferencesBodyType13',
            'PostV1PreferencesBodyType14', 'PostV1PreferencesBodyType15',
            'PostV1PreferencesBodyType16', 'PostV1PreferencesBodyType17',
            'PostV1PreferencesBodyType18', 'PostV1PreferencesBodyType19',
            'PostV1PreferencesBodyType2', 'PostV1PreferencesBodyType20',
            'PostV1PreferencesBodyType21', 'PostV1PreferencesBodyType3', 'PostV1PreferencesBodyType4',
            'PostV1PreferencesBodyType5', 'PostV1PreferencesBodyType6', 'PostV1PreferencesBodyType7',
            'PostV1PreferencesBodyType8', 'PostV1PreferencesBodyType9']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[PostV1PreferencesResponse200, PostV1PreferencesResponse400, PostV1PreferencesResponse401, PostV1PreferencesResponse403, PostV1PreferencesResponse404, PostV1PreferencesResponse422, PostV1PreferencesResponse429, PostV1PreferencesResponse500, PostV1PreferencesResponse502, PostV1PreferencesResponse503, PostV1PreferencesResponse504]]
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
    body: Union[
        "PostV1PreferencesBodyType0",
        "PostV1PreferencesBodyType1",
        "PostV1PreferencesBodyType10",
        "PostV1PreferencesBodyType11",
        "PostV1PreferencesBodyType12",
        "PostV1PreferencesBodyType13",
        "PostV1PreferencesBodyType14",
        "PostV1PreferencesBodyType15",
        "PostV1PreferencesBodyType16",
        "PostV1PreferencesBodyType17",
        "PostV1PreferencesBodyType18",
        "PostV1PreferencesBodyType19",
        "PostV1PreferencesBodyType2",
        "PostV1PreferencesBodyType20",
        "PostV1PreferencesBodyType21",
        "PostV1PreferencesBodyType3",
        "PostV1PreferencesBodyType4",
        "PostV1PreferencesBodyType5",
        "PostV1PreferencesBodyType6",
        "PostV1PreferencesBodyType7",
        "PostV1PreferencesBodyType8",
        "PostV1PreferencesBodyType9",
    ],
    mushaf_id: PostV1PreferencesMushafId,
) -> Optional[
    Union[
        PostV1PreferencesResponse200,
        PostV1PreferencesResponse400,
        PostV1PreferencesResponse401,
        PostV1PreferencesResponse403,
        PostV1PreferencesResponse404,
        PostV1PreferencesResponse422,
        PostV1PreferencesResponse429,
        PostV1PreferencesResponse500,
        PostV1PreferencesResponse502,
        PostV1PreferencesResponse503,
        PostV1PreferencesResponse504,
    ]
]:
    """Add or update preference

     Add or update one user preferences group like favorite Tafsirs or translations.

    Args:
        mushaf_id (PostV1PreferencesMushafId): The id of the Mushaf being used.

            1 = QCFV2

              2 = QCFV1

              3 = Indopak

              4 = UthmaniHafs

              5 = KFGQPCHAFS

              6 = Indopak15Lines

              7 = Indopak16Lines

              11 = Tajweeed

              19 = QCFTajweedV4 Example: 4.
        body (Union['PostV1PreferencesBodyType0', 'PostV1PreferencesBodyType1',
            'PostV1PreferencesBodyType10', 'PostV1PreferencesBodyType11',
            'PostV1PreferencesBodyType12', 'PostV1PreferencesBodyType13',
            'PostV1PreferencesBodyType14', 'PostV1PreferencesBodyType15',
            'PostV1PreferencesBodyType16', 'PostV1PreferencesBodyType17',
            'PostV1PreferencesBodyType18', 'PostV1PreferencesBodyType19',
            'PostV1PreferencesBodyType2', 'PostV1PreferencesBodyType20',
            'PostV1PreferencesBodyType21', 'PostV1PreferencesBodyType3', 'PostV1PreferencesBodyType4',
            'PostV1PreferencesBodyType5', 'PostV1PreferencesBodyType6', 'PostV1PreferencesBodyType7',
            'PostV1PreferencesBodyType8', 'PostV1PreferencesBodyType9']):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[PostV1PreferencesResponse200, PostV1PreferencesResponse400, PostV1PreferencesResponse401, PostV1PreferencesResponse403, PostV1PreferencesResponse404, PostV1PreferencesResponse422, PostV1PreferencesResponse429, PostV1PreferencesResponse500, PostV1PreferencesResponse502, PostV1PreferencesResponse503, PostV1PreferencesResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            mushaf_id=mushaf_id,
        )
    ).parsed
