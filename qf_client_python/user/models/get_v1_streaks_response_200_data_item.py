from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_v1_streaks_response_200_data_item_status import (
    GetV1StreaksResponse200DataItemStatus,
)

T = TypeVar("T", bound="GetV1StreaksResponse200DataItem")


@_attrs_define
class GetV1StreaksResponse200DataItem:
    """
    Attributes:
        id (str): The id of the streak. Example: cmeswvfn7000fd29412xt2gxq.
        start_date (str): The date of the streak. Example: 2023-09-01.
        end_date (str): The date of the streak. Example: 2023-09-31.
        status (GetV1StreaksResponse200DataItemStatus): The status of the streak. Example: ACTIVE.
        days (int): The number of days the streak is/was active for. Example: 5.
    """

    id: str
    start_date: str
    end_date: str
    status: GetV1StreaksResponse200DataItemStatus
    days: int

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        start_date = self.start_date

        end_date = self.end_date

        status = self.status.value

        days = self.days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "startDate": start_date,
                "endDate": end_date,
                "status": status,
                "days": days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        start_date = d.pop("startDate")

        end_date = d.pop("endDate")

        status = GetV1StreaksResponse200DataItemStatus(d.pop("status"))

        days = d.pop("days")

        get_v1_streaks_response_200_data_item = cls(
            id=id,
            start_date=start_date,
            end_date=end_date,
            status=status,
            days=days,
        )

        return get_v1_streaks_response_200_data_item
