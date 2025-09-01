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
    from ..models.get_v1_goals_estimate_response_200_data_week_item import (
        GetV1GoalsEstimateResponse200DataWeekItem,
    )


T = TypeVar("T", bound="GetV1GoalsEstimateResponse200Data")


@_attrs_define
class GetV1GoalsEstimateResponse200Data:
    """
    Attributes:
        week (Union[Unset, list['GetV1GoalsEstimateResponse200DataWeekItem']]):
    """

    week: Union[Unset, list["GetV1GoalsEstimateResponse200DataWeekItem"]] = UNSET

    def to_dict(self) -> dict[str, Any]:
        week: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.week, Unset):
            week = []
            for week_item_data in self.week:
                week_item = week_item_data.to_dict()
                week.append(week_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if week is not UNSET:
            field_dict["week"] = week

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_goals_estimate_response_200_data_week_item import (
            GetV1GoalsEstimateResponse200DataWeekItem,
        )

        d = dict(src_dict)
        week = []
        _week = d.pop("week", UNSET)
        for week_item_data in _week or []:
            week_item = GetV1GoalsEstimateResponse200DataWeekItem.from_dict(
                week_item_data
            )

            week.append(week_item)

        get_v1_goals_estimate_response_200_data = cls(
            week=week,
        )

        return get_v1_goals_estimate_response_200_data
