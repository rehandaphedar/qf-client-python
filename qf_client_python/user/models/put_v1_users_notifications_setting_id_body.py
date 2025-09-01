from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PutV1UsersNotificationsSettingIdBody")


@_attrs_define
class PutV1UsersNotificationsSettingIdBody:
    """
    Attributes:
        emails_disabled (Union[Unset, bool]): Disable Email Notifications
        follow_notification (Union[Unset, bool]): User receives an email when someone follows the user
        followed_user_added_post_notification (Union[Unset, bool]): User receives an email when someone the user follows
            adds a new post.
        post_commented_notification (Union[Unset, bool]): Receive email when someone comments on the user's post.
        post_liked_notification (Union[Unset, bool]): Receive email when someone likes the user's post.
        mention_notification (Union[Unset, bool]): User receives an email when someone mentions the user in a post or
            comment.
        added_post_in_group_notification (Union[Unset, bool]): User receives an email when someone in a group the user
            is in creates a new post.
        follow_push_notification (Union[Unset, bool]): User receives a notification when someone follows the user.
        followed_user_added_post_push_notification (Union[Unset, bool]): User receives a notification when someone that
            the user follows adds a new post.
        post_commented_push_notification (Union[Unset, bool]): User receives a notification when someone comments on the
            user's post.
        post_liked_push_notification (Union[Unset, bool]): User receives a notification when someone likes the user's
            post.
        mention_push_notification (Union[Unset, bool]): User receives a notification when someone mentions the user in a
            post or comment.
        added_post_in_group_push_notification (Union[Unset, bool]): User receives a notification when someone in a group
            the user is in creates a new post.
    """

    emails_disabled: Union[Unset, bool] = UNSET
    follow_notification: Union[Unset, bool] = UNSET
    followed_user_added_post_notification: Union[Unset, bool] = UNSET
    post_commented_notification: Union[Unset, bool] = UNSET
    post_liked_notification: Union[Unset, bool] = UNSET
    mention_notification: Union[Unset, bool] = UNSET
    added_post_in_group_notification: Union[Unset, bool] = UNSET
    follow_push_notification: Union[Unset, bool] = UNSET
    followed_user_added_post_push_notification: Union[Unset, bool] = UNSET
    post_commented_push_notification: Union[Unset, bool] = UNSET
    post_liked_push_notification: Union[Unset, bool] = UNSET
    mention_push_notification: Union[Unset, bool] = UNSET
    added_post_in_group_push_notification: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        emails_disabled = self.emails_disabled

        follow_notification = self.follow_notification

        followed_user_added_post_notification = (
            self.followed_user_added_post_notification
        )

        post_commented_notification = self.post_commented_notification

        post_liked_notification = self.post_liked_notification

        mention_notification = self.mention_notification

        added_post_in_group_notification = self.added_post_in_group_notification

        follow_push_notification = self.follow_push_notification

        followed_user_added_post_push_notification = (
            self.followed_user_added_post_push_notification
        )

        post_commented_push_notification = self.post_commented_push_notification

        post_liked_push_notification = self.post_liked_push_notification

        mention_push_notification = self.mention_push_notification

        added_post_in_group_push_notification = (
            self.added_post_in_group_push_notification
        )

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emails_disabled is not UNSET:
            field_dict["emailsDisabled"] = emails_disabled
        if follow_notification is not UNSET:
            field_dict["followNotification"] = follow_notification
        if followed_user_added_post_notification is not UNSET:
            field_dict["followedUserAddedPostNotification"] = (
                followed_user_added_post_notification
            )
        if post_commented_notification is not UNSET:
            field_dict["postCommentedNotification"] = post_commented_notification
        if post_liked_notification is not UNSET:
            field_dict["postLikedNotification"] = post_liked_notification
        if mention_notification is not UNSET:
            field_dict["mentionNotification"] = mention_notification
        if added_post_in_group_notification is not UNSET:
            field_dict["addedPostInGroupNotification"] = (
                added_post_in_group_notification
            )
        if follow_push_notification is not UNSET:
            field_dict["followPushNotification"] = follow_push_notification
        if followed_user_added_post_push_notification is not UNSET:
            field_dict["followedUserAddedPostPushNotification"] = (
                followed_user_added_post_push_notification
            )
        if post_commented_push_notification is not UNSET:
            field_dict["postCommentedPushNotification"] = (
                post_commented_push_notification
            )
        if post_liked_push_notification is not UNSET:
            field_dict["postLikedPushNotification"] = post_liked_push_notification
        if mention_push_notification is not UNSET:
            field_dict["mentionPushNotification"] = mention_push_notification
        if added_post_in_group_push_notification is not UNSET:
            field_dict["addedPostInGroupPushNotification"] = (
                added_post_in_group_push_notification
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        emails_disabled = d.pop("emailsDisabled", UNSET)

        follow_notification = d.pop("followNotification", UNSET)

        followed_user_added_post_notification = d.pop(
            "followedUserAddedPostNotification", UNSET
        )

        post_commented_notification = d.pop("postCommentedNotification", UNSET)

        post_liked_notification = d.pop("postLikedNotification", UNSET)

        mention_notification = d.pop("mentionNotification", UNSET)

        added_post_in_group_notification = d.pop("addedPostInGroupNotification", UNSET)

        follow_push_notification = d.pop("followPushNotification", UNSET)

        followed_user_added_post_push_notification = d.pop(
            "followedUserAddedPostPushNotification", UNSET
        )

        post_commented_push_notification = d.pop("postCommentedPushNotification", UNSET)

        post_liked_push_notification = d.pop("postLikedPushNotification", UNSET)

        mention_push_notification = d.pop("mentionPushNotification", UNSET)

        added_post_in_group_push_notification = d.pop(
            "addedPostInGroupPushNotification", UNSET
        )

        put_v1_users_notifications_setting_id_body = cls(
            emails_disabled=emails_disabled,
            follow_notification=follow_notification,
            followed_user_added_post_notification=followed_user_added_post_notification,
            post_commented_notification=post_commented_notification,
            post_liked_notification=post_liked_notification,
            mention_notification=mention_notification,
            added_post_in_group_notification=added_post_in_group_notification,
            follow_push_notification=follow_push_notification,
            followed_user_added_post_push_notification=followed_user_added_post_push_notification,
            post_commented_push_notification=post_commented_push_notification,
            post_liked_push_notification=post_liked_push_notification,
            mention_push_notification=mention_push_notification,
            added_post_in_group_push_notification=added_post_in_group_push_notification,
        )

        return put_v1_users_notifications_setting_id_body
