from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..models.post_v1_goals_body_category import PostV1GoalsBodyCategory
from ..models.post_v1_goals_body_type import PostV1GoalsBodyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostV1GoalsBody")


@_attrs_define
class PostV1GoalsBody:
    """
    Attributes:
        type_ (PostV1GoalsBodyType): The type of the goal. Example: QURAN_TIME.
        amount (Union[int, str]): The amount of the goal. Depending on the goal type, the amount value and format will
            be different
        category (PostV1GoalsBodyCategory): The category of the goal
        duration (Union[Unset, int]): The duration of the goal in days. If it's empty it means the goal is a daily goal
            and not duration-based.
    """

    type_: PostV1GoalsBodyType
    amount: Union[int, str]
    category: PostV1GoalsBodyCategory
    duration: Union[Unset, int] = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        amount: Union[int, str]
        amount = self.amount

        category = self.category.value

        duration = self.duration

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "amount": amount,
                "category": category,
            }
        )
        if duration is not UNSET:
            field_dict["duration"] = duration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = PostV1GoalsBodyType(d.pop("type"))

        def _parse_amount(data: object) -> Union[int, str]:
            return cast(Union[int, str], data)

        amount = _parse_amount(d.pop("amount"))

        category = PostV1GoalsBodyCategory(d.pop("category"))

        duration = d.pop("duration", UNSET)

        post_v1_goals_body = cls(
            type_=type_,
            amount=amount,
            category=category,
            duration=duration,
        )

        return post_v1_goals_body
