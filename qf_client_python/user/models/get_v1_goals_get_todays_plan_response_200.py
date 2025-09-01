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
    from ..models.get_v1_goals_get_todays_plan_response_200_when_user_has_a_goal import (
        GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal,
    )


T = TypeVar("T", bound="GetV1GoalsGetTodaysPlanResponse200")


@_attrs_define
class GetV1GoalsGetTodaysPlanResponse200:
    """
    Attributes:
        success (Union[Unset, bool]):  Example: True.
        data (Union['GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal', Unset]):
    """

    success: Union[Unset, bool] = UNSET
    data: Union["GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal", Unset] = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: Union[Unset, dict[str, Any]]
        if isinstance(self.data, Unset):
            data = UNSET
        else:
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_goals_get_todays_plan_response_200_when_user_has_a_goal import (
            GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        def _parse_data(
            data: object,
        ) -> Union["GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal", Unset]:
            if isinstance(data, Unset):
                return data
            if not isinstance(data, dict):
                raise TypeError()
            data_when_user_has_a_goal = (
                GetV1GoalsGetTodaysPlanResponse200WhenUserHasAGoal.from_dict(data)
            )

            return data_when_user_has_a_goal

        data = _parse_data(d.pop("data", UNSET))

        get_v1_goals_get_todays_plan_response_200 = cls(
            success=success,
            data=data,
        )

        return get_v1_goals_get_todays_plan_response_200
