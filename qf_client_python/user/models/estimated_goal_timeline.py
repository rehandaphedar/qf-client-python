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
    from ..models.estimated_goal_timeline_week_item import EstimatedGoalTimelineWeekItem


T = TypeVar("T", bound="EstimatedGoalTimeline")


@_attrs_define
class EstimatedGoalTimeline:
    """
    Attributes:
        week (Union[Unset, list['EstimatedGoalTimelineWeekItem']]):
    """

    week: Union[Unset, list["EstimatedGoalTimelineWeekItem"]] = UNSET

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
        from ..models.estimated_goal_timeline_week_item import (
            EstimatedGoalTimelineWeekItem,
        )

        d = dict(src_dict)
        week = []
        _week = d.pop("week", UNSET)
        for week_item_data in _week or []:
            week_item = EstimatedGoalTimelineWeekItem.from_dict(week_item_data)

            week.append(week_item)

        estimated_goal_timeline = cls(
            week=week,
        )

        return estimated_goal_timeline
