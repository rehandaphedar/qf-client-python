from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.post_v1_users_username_register_android_device_response_200_data_message import (
    PostV1UsersUsernameRegisterAndroidDeviceResponse200DataMessage,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1UsersUsernameRegisterAndroidDeviceResponse200Data")


@_attrs_define
class PostV1UsersUsernameRegisterAndroidDeviceResponse200Data:
    """
    Attributes:
        message (Union[Unset, PostV1UsersUsernameRegisterAndroidDeviceResponse200DataMessage]):
    """

    message: Union[
        Unset, PostV1UsersUsernameRegisterAndroidDeviceResponse200DataMessage
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        message: Union[Unset, str] = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _message = d.pop("message", UNSET)
        message: Union[
            Unset, PostV1UsersUsernameRegisterAndroidDeviceResponse200DataMessage
        ]
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = PostV1UsersUsernameRegisterAndroidDeviceResponse200DataMessage(
                _message
            )

        post_v1_users_username_register_android_device_response_200_data = cls(
            message=message,
        )

        return post_v1_users_username_register_android_device_response_200_data
