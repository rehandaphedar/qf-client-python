from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_v1_posts_filters import GetV1PostsFilters
from ...models.get_v1_posts_response_200 import GetV1PostsResponse200
from ...models.get_v1_posts_response_400 import GetV1PostsResponse400
from ...models.get_v1_posts_response_401 import GetV1PostsResponse401
from ...models.get_v1_posts_response_403 import GetV1PostsResponse403
from ...models.get_v1_posts_response_404 import GetV1PostsResponse404
from ...models.get_v1_posts_response_422 import GetV1PostsResponse422
from ...models.get_v1_posts_response_429 import GetV1PostsResponse429
from ...models.get_v1_posts_response_500 import GetV1PostsResponse500
from ...models.get_v1_posts_response_502 import GetV1PostsResponse502
from ...models.get_v1_posts_response_503 import GetV1PostsResponse503
from ...models.get_v1_posts_response_504 import GetV1PostsResponse504
from ...models.get_v1_posts_tab import GetV1PostsTab
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    exact_ayah: Union[Unset, bool] = False,
    languages: Union[Unset, str] = UNSET,
    scholars_posts: Union[Unset, bool] = UNSET,
    author_ids: Union[Unset, list[int]] = UNSET,
    students_of_knowledge_posts: Union[Unset, bool] = UNSET,
    verified: Union[Unset, bool] = UNSET,
    approved: Union[Unset, bool] = UNSET,
    updated_since: Union[Unset, str] = UNSET,
    filters: Union[Unset, "GetV1PostsFilters"] = UNSET,
    tab: Union[Unset, GetV1PostsTab] = GetV1PostsTab.MOST_POPULAR,
    feed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["exactAyah"] = exact_ayah

    params["languages"] = languages

    params["scholarsPosts"] = scholars_posts

    json_author_ids: Union[Unset, list[int]] = UNSET
    if not isinstance(author_ids, Unset):
        json_author_ids = author_ids

    params["authorIds"] = json_author_ids

    params["studentsOfKnowledgePosts"] = students_of_knowledge_posts

    params["verified"] = verified

    params["approved"] = approved

    params["updatedSince"] = updated_since

    json_filters: Union[Unset, dict[str, Any]] = UNSET
    if not isinstance(filters, Unset):
        json_filters = filters.to_dict()
    if not isinstance(json_filters, Unset):
        params.update(json_filters)

    json_tab: Union[Unset, str] = UNSET
    if not isinstance(tab, Unset):
        json_tab = tab.value

    params["tab"] = json_tab

    params["feed"] = feed

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/posts/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        GetV1PostsResponse200,
        GetV1PostsResponse400,
        GetV1PostsResponse401,
        GetV1PostsResponse403,
        GetV1PostsResponse404,
        GetV1PostsResponse422,
        GetV1PostsResponse429,
        GetV1PostsResponse500,
        GetV1PostsResponse502,
        GetV1PostsResponse503,
        GetV1PostsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = GetV1PostsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetV1PostsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GetV1PostsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetV1PostsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetV1PostsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetV1PostsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = GetV1PostsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetV1PostsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GetV1PostsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = GetV1PostsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = GetV1PostsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        GetV1PostsResponse200,
        GetV1PostsResponse400,
        GetV1PostsResponse401,
        GetV1PostsResponse403,
        GetV1PostsResponse404,
        GetV1PostsResponse422,
        GetV1PostsResponse429,
        GetV1PostsResponse500,
        GetV1PostsResponse502,
        GetV1PostsResponse503,
        GetV1PostsResponse504,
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
    exact_ayah: Union[Unset, bool] = False,
    languages: Union[Unset, str] = UNSET,
    scholars_posts: Union[Unset, bool] = UNSET,
    author_ids: Union[Unset, list[int]] = UNSET,
    students_of_knowledge_posts: Union[Unset, bool] = UNSET,
    verified: Union[Unset, bool] = UNSET,
    approved: Union[Unset, bool] = UNSET,
    updated_since: Union[Unset, str] = UNSET,
    filters: Union[Unset, "GetV1PostsFilters"] = UNSET,
    tab: Union[Unset, GetV1PostsTab] = GetV1PostsTab.MOST_POPULAR,
    feed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
) -> Response[
    Union[
        GetV1PostsResponse200,
        GetV1PostsResponse400,
        GetV1PostsResponse401,
        GetV1PostsResponse403,
        GetV1PostsResponse404,
        GetV1PostsResponse422,
        GetV1PostsResponse429,
        GetV1PostsResponse500,
        GetV1PostsResponse502,
        GetV1PostsResponse503,
        GetV1PostsResponse504,
    ]
]:
    """Get posts

     Get list of posts.

    Args:
        exact_ayah (Union[Unset, bool]): Get posts of an exact Ayah only and not of range of Ayahs
            (the default behavior). Default: False. Example: True.
        languages (Union[Unset, str]): Comma-separated language iso codes, to fetch posts in a
            specific language(s). Example: en,ar.
        scholars_posts (Union[Unset, bool]): Include posts of scholars Example: True.
        author_ids (Union[Unset, list[int]]): The Ids of the authors of the posts Example:
            [111312].
        students_of_knowledge_posts (Union[Unset, bool]): Include posts of students of knowledge
            Example: True.
        verified (Union[Unset, bool]): Include verified posts Example: True.
        approved (Union[Unset, bool]): Include approved posts Example: True.
        updated_since (Union[Unset, str]): Get posts that are updated after the given date
            (inclusive). Example: 10-02-2015 05:05:06 PM.
        filters (Union[Unset, GetV1PostsFilters]): Further customize the results, you can fetch
            posts of specific members, post that have specific tags, post for specific surah, ayah
            range or single ayah etc.
        tab (Union[Unset, GetV1PostsTab]): **`newest`** = Recent posts will be at the top.

              **`following`** = Get posts of authors the current user is following.

              **`draft`** = Get current user's private posts.

              **`favorite`** = Get current user's favorite posts.

              **`most_popular`** = Get most popular posts.

              **`only_room_members`** = Get posts that are posted by current room members.

              **`public`** = Include public posts of private rooms.

              **`feed`** = When passed, this will ignore most passed filters and send `verified` posts
            (if `verified` = `true`), posts by scholars and student of knowledge, verified posts,
            posts from author the user is following. Default: GetV1PostsTab.MOST_POPULAR. Example:
            most_popular.
        feed (Union[Unset, bool]): Include only trusted posts and posts by author the user is
            following.
        page (Union[Unset, int]): The current post page. Each page will have 25 posts by default.
            `pages` response field will have the total number of pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1PostsResponse200, GetV1PostsResponse400, GetV1PostsResponse401, GetV1PostsResponse403, GetV1PostsResponse404, GetV1PostsResponse422, GetV1PostsResponse429, GetV1PostsResponse500, GetV1PostsResponse502, GetV1PostsResponse503, GetV1PostsResponse504]]
    """

    kwargs = _get_kwargs(
        exact_ayah=exact_ayah,
        languages=languages,
        scholars_posts=scholars_posts,
        author_ids=author_ids,
        students_of_knowledge_posts=students_of_knowledge_posts,
        verified=verified,
        approved=approved,
        updated_since=updated_since,
        filters=filters,
        tab=tab,
        feed=feed,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    exact_ayah: Union[Unset, bool] = False,
    languages: Union[Unset, str] = UNSET,
    scholars_posts: Union[Unset, bool] = UNSET,
    author_ids: Union[Unset, list[int]] = UNSET,
    students_of_knowledge_posts: Union[Unset, bool] = UNSET,
    verified: Union[Unset, bool] = UNSET,
    approved: Union[Unset, bool] = UNSET,
    updated_since: Union[Unset, str] = UNSET,
    filters: Union[Unset, "GetV1PostsFilters"] = UNSET,
    tab: Union[Unset, GetV1PostsTab] = GetV1PostsTab.MOST_POPULAR,
    feed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
) -> Optional[
    Union[
        GetV1PostsResponse200,
        GetV1PostsResponse400,
        GetV1PostsResponse401,
        GetV1PostsResponse403,
        GetV1PostsResponse404,
        GetV1PostsResponse422,
        GetV1PostsResponse429,
        GetV1PostsResponse500,
        GetV1PostsResponse502,
        GetV1PostsResponse503,
        GetV1PostsResponse504,
    ]
]:
    """Get posts

     Get list of posts.

    Args:
        exact_ayah (Union[Unset, bool]): Get posts of an exact Ayah only and not of range of Ayahs
            (the default behavior). Default: False. Example: True.
        languages (Union[Unset, str]): Comma-separated language iso codes, to fetch posts in a
            specific language(s). Example: en,ar.
        scholars_posts (Union[Unset, bool]): Include posts of scholars Example: True.
        author_ids (Union[Unset, list[int]]): The Ids of the authors of the posts Example:
            [111312].
        students_of_knowledge_posts (Union[Unset, bool]): Include posts of students of knowledge
            Example: True.
        verified (Union[Unset, bool]): Include verified posts Example: True.
        approved (Union[Unset, bool]): Include approved posts Example: True.
        updated_since (Union[Unset, str]): Get posts that are updated after the given date
            (inclusive). Example: 10-02-2015 05:05:06 PM.
        filters (Union[Unset, GetV1PostsFilters]): Further customize the results, you can fetch
            posts of specific members, post that have specific tags, post for specific surah, ayah
            range or single ayah etc.
        tab (Union[Unset, GetV1PostsTab]): **`newest`** = Recent posts will be at the top.

              **`following`** = Get posts of authors the current user is following.

              **`draft`** = Get current user's private posts.

              **`favorite`** = Get current user's favorite posts.

              **`most_popular`** = Get most popular posts.

              **`only_room_members`** = Get posts that are posted by current room members.

              **`public`** = Include public posts of private rooms.

              **`feed`** = When passed, this will ignore most passed filters and send `verified` posts
            (if `verified` = `true`), posts by scholars and student of knowledge, verified posts,
            posts from author the user is following. Default: GetV1PostsTab.MOST_POPULAR. Example:
            most_popular.
        feed (Union[Unset, bool]): Include only trusted posts and posts by author the user is
            following.
        page (Union[Unset, int]): The current post page. Each page will have 25 posts by default.
            `pages` response field will have the total number of pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1PostsResponse200, GetV1PostsResponse400, GetV1PostsResponse401, GetV1PostsResponse403, GetV1PostsResponse404, GetV1PostsResponse422, GetV1PostsResponse429, GetV1PostsResponse500, GetV1PostsResponse502, GetV1PostsResponse503, GetV1PostsResponse504]
    """

    return sync_detailed(
        client=client,
        exact_ayah=exact_ayah,
        languages=languages,
        scholars_posts=scholars_posts,
        author_ids=author_ids,
        students_of_knowledge_posts=students_of_knowledge_posts,
        verified=verified,
        approved=approved,
        updated_since=updated_since,
        filters=filters,
        tab=tab,
        feed=feed,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    exact_ayah: Union[Unset, bool] = False,
    languages: Union[Unset, str] = UNSET,
    scholars_posts: Union[Unset, bool] = UNSET,
    author_ids: Union[Unset, list[int]] = UNSET,
    students_of_knowledge_posts: Union[Unset, bool] = UNSET,
    verified: Union[Unset, bool] = UNSET,
    approved: Union[Unset, bool] = UNSET,
    updated_since: Union[Unset, str] = UNSET,
    filters: Union[Unset, "GetV1PostsFilters"] = UNSET,
    tab: Union[Unset, GetV1PostsTab] = GetV1PostsTab.MOST_POPULAR,
    feed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
) -> Response[
    Union[
        GetV1PostsResponse200,
        GetV1PostsResponse400,
        GetV1PostsResponse401,
        GetV1PostsResponse403,
        GetV1PostsResponse404,
        GetV1PostsResponse422,
        GetV1PostsResponse429,
        GetV1PostsResponse500,
        GetV1PostsResponse502,
        GetV1PostsResponse503,
        GetV1PostsResponse504,
    ]
]:
    """Get posts

     Get list of posts.

    Args:
        exact_ayah (Union[Unset, bool]): Get posts of an exact Ayah only and not of range of Ayahs
            (the default behavior). Default: False. Example: True.
        languages (Union[Unset, str]): Comma-separated language iso codes, to fetch posts in a
            specific language(s). Example: en,ar.
        scholars_posts (Union[Unset, bool]): Include posts of scholars Example: True.
        author_ids (Union[Unset, list[int]]): The Ids of the authors of the posts Example:
            [111312].
        students_of_knowledge_posts (Union[Unset, bool]): Include posts of students of knowledge
            Example: True.
        verified (Union[Unset, bool]): Include verified posts Example: True.
        approved (Union[Unset, bool]): Include approved posts Example: True.
        updated_since (Union[Unset, str]): Get posts that are updated after the given date
            (inclusive). Example: 10-02-2015 05:05:06 PM.
        filters (Union[Unset, GetV1PostsFilters]): Further customize the results, you can fetch
            posts of specific members, post that have specific tags, post for specific surah, ayah
            range or single ayah etc.
        tab (Union[Unset, GetV1PostsTab]): **`newest`** = Recent posts will be at the top.

              **`following`** = Get posts of authors the current user is following.

              **`draft`** = Get current user's private posts.

              **`favorite`** = Get current user's favorite posts.

              **`most_popular`** = Get most popular posts.

              **`only_room_members`** = Get posts that are posted by current room members.

              **`public`** = Include public posts of private rooms.

              **`feed`** = When passed, this will ignore most passed filters and send `verified` posts
            (if `verified` = `true`), posts by scholars and student of knowledge, verified posts,
            posts from author the user is following. Default: GetV1PostsTab.MOST_POPULAR. Example:
            most_popular.
        feed (Union[Unset, bool]): Include only trusted posts and posts by author the user is
            following.
        page (Union[Unset, int]): The current post page. Each page will have 25 posts by default.
            `pages` response field will have the total number of pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[GetV1PostsResponse200, GetV1PostsResponse400, GetV1PostsResponse401, GetV1PostsResponse403, GetV1PostsResponse404, GetV1PostsResponse422, GetV1PostsResponse429, GetV1PostsResponse500, GetV1PostsResponse502, GetV1PostsResponse503, GetV1PostsResponse504]]
    """

    kwargs = _get_kwargs(
        exact_ayah=exact_ayah,
        languages=languages,
        scholars_posts=scholars_posts,
        author_ids=author_ids,
        students_of_knowledge_posts=students_of_knowledge_posts,
        verified=verified,
        approved=approved,
        updated_since=updated_since,
        filters=filters,
        tab=tab,
        feed=feed,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    exact_ayah: Union[Unset, bool] = False,
    languages: Union[Unset, str] = UNSET,
    scholars_posts: Union[Unset, bool] = UNSET,
    author_ids: Union[Unset, list[int]] = UNSET,
    students_of_knowledge_posts: Union[Unset, bool] = UNSET,
    verified: Union[Unset, bool] = UNSET,
    approved: Union[Unset, bool] = UNSET,
    updated_since: Union[Unset, str] = UNSET,
    filters: Union[Unset, "GetV1PostsFilters"] = UNSET,
    tab: Union[Unset, GetV1PostsTab] = GetV1PostsTab.MOST_POPULAR,
    feed: Union[Unset, bool] = UNSET,
    page: Union[Unset, int] = UNSET,
) -> Optional[
    Union[
        GetV1PostsResponse200,
        GetV1PostsResponse400,
        GetV1PostsResponse401,
        GetV1PostsResponse403,
        GetV1PostsResponse404,
        GetV1PostsResponse422,
        GetV1PostsResponse429,
        GetV1PostsResponse500,
        GetV1PostsResponse502,
        GetV1PostsResponse503,
        GetV1PostsResponse504,
    ]
]:
    """Get posts

     Get list of posts.

    Args:
        exact_ayah (Union[Unset, bool]): Get posts of an exact Ayah only and not of range of Ayahs
            (the default behavior). Default: False. Example: True.
        languages (Union[Unset, str]): Comma-separated language iso codes, to fetch posts in a
            specific language(s). Example: en,ar.
        scholars_posts (Union[Unset, bool]): Include posts of scholars Example: True.
        author_ids (Union[Unset, list[int]]): The Ids of the authors of the posts Example:
            [111312].
        students_of_knowledge_posts (Union[Unset, bool]): Include posts of students of knowledge
            Example: True.
        verified (Union[Unset, bool]): Include verified posts Example: True.
        approved (Union[Unset, bool]): Include approved posts Example: True.
        updated_since (Union[Unset, str]): Get posts that are updated after the given date
            (inclusive). Example: 10-02-2015 05:05:06 PM.
        filters (Union[Unset, GetV1PostsFilters]): Further customize the results, you can fetch
            posts of specific members, post that have specific tags, post for specific surah, ayah
            range or single ayah etc.
        tab (Union[Unset, GetV1PostsTab]): **`newest`** = Recent posts will be at the top.

              **`following`** = Get posts of authors the current user is following.

              **`draft`** = Get current user's private posts.

              **`favorite`** = Get current user's favorite posts.

              **`most_popular`** = Get most popular posts.

              **`only_room_members`** = Get posts that are posted by current room members.

              **`public`** = Include public posts of private rooms.

              **`feed`** = When passed, this will ignore most passed filters and send `verified` posts
            (if `verified` = `true`), posts by scholars and student of knowledge, verified posts,
            posts from author the user is following. Default: GetV1PostsTab.MOST_POPULAR. Example:
            most_popular.
        feed (Union[Unset, bool]): Include only trusted posts and posts by author the user is
            following.
        page (Union[Unset, int]): The current post page. Each page will have 25 posts by default.
            `pages` response field will have the total number of pages.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[GetV1PostsResponse200, GetV1PostsResponse400, GetV1PostsResponse401, GetV1PostsResponse403, GetV1PostsResponse404, GetV1PostsResponse422, GetV1PostsResponse429, GetV1PostsResponse500, GetV1PostsResponse502, GetV1PostsResponse503, GetV1PostsResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            exact_ayah=exact_ayah,
            languages=languages,
            scholars_posts=scholars_posts,
            author_ids=author_ids,
            students_of_knowledge_posts=students_of_knowledge_posts,
            verified=verified,
            approved=approved,
            updated_since=updated_since,
            filters=filters,
            tab=tab,
            feed=feed,
            page=page,
        )
    ).parsed
