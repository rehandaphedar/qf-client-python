from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1UsersUsernameRegisterAndroidDeviceBody")


@_attrs_define
class PostV1UsersUsernameRegisterAndroidDeviceBody:
    """
    Attributes:
        registration_id (str): The Android device registration id of the user. Example: cTpvB--
            yRgio45nWa971dO:APA91bHGyLZNS3PPSQmGFHV6CuuU1_nBz-
            eXqojEmN9qMfgcBQHqvUF8C09Ya50-aOOwYRVJIbTpy8mZ4LTiqcWlRZuIshdtvmcZ6u1w7XUqelf48EOmG3f6SH1HCha8G924Px9tiScm.
    """

    registration_id: str

    def to_dict(self) -> dict[str, Any]:
        registration_id = self.registration_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "registrationId": registration_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registration_id = d.pop("registrationId")

        post_v1_users_username_register_android_device_body = cls(
            registration_id=registration_id,
        )

        return post_v1_users_username_register_android_device_body
