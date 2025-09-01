from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_users_notifications_response_200_data_notifications_item import (
        GetV1UsersNotificationsResponse200DataNotificationsItem,
    )


T = TypeVar("T", bound="GetV1UsersNotificationsResponse200Data")


@_attrs_define
class GetV1UsersNotificationsResponse200Data:
    """
    Attributes:
        notifications (Union[Unset, list['GetV1UsersNotificationsResponse200DataNotificationsItem']]):
    """

    notifications: Union[
        Unset, list["GetV1UsersNotificationsResponse200DataNotificationsItem"]
    ] = UNSET

    def to_dict(self) -> dict[str, Any]:
        notifications: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = []
            for notifications_item_data in self.notifications:
                notifications_item = notifications_item_data.to_dict()
                notifications.append(notifications_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if notifications is not UNSET:
            field_dict["notifications"] = notifications

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_users_notifications_response_200_data_notifications_item import (
            GetV1UsersNotificationsResponse200DataNotificationsItem,
        )

        d = dict(src_dict)
        notifications = []
        _notifications = d.pop("notifications", UNSET)
        for notifications_item_data in _notifications or []:
            notifications_item = (
                GetV1UsersNotificationsResponse200DataNotificationsItem.from_dict(
                    notifications_item_data
                )
            )

            notifications.append(notifications_item)

        get_v1_users_notifications_response_200_data = cls(
            notifications=notifications,
        )

        return get_v1_users_notifications_response_200_data
