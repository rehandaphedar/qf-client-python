from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.put_v1_users_notifications_setting_id_response_200_data_message import (
    PutV1UsersNotificationsSettingIdResponse200DataMessage,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PutV1UsersNotificationsSettingIdResponse200Data")


@_attrs_define
class PutV1UsersNotificationsSettingIdResponse200Data:
    """
    Attributes:
        message (Union[Unset, PutV1UsersNotificationsSettingIdResponse200DataMessage]):
    """

    message: Union[Unset, PutV1UsersNotificationsSettingIdResponse200DataMessage] = (
        UNSET
    )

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
        message: Union[Unset, PutV1UsersNotificationsSettingIdResponse200DataMessage]
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = PutV1UsersNotificationsSettingIdResponse200DataMessage(_message)

        put_v1_users_notifications_setting_id_response_200_data = cls(
            message=message,
        )

        return put_v1_users_notifications_setting_id_response_200_data
