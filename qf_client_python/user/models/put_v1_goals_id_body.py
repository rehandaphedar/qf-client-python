from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define

from ..models.put_v1_goals_id_body_category import PutV1GoalsIdBodyCategory
from ..models.put_v1_goals_id_body_type import PutV1GoalsIdBodyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PutV1GoalsIdBody")


@_attrs_define
class PutV1GoalsIdBody:
    """
    Attributes:
        type_ (Union[Unset, PutV1GoalsIdBodyType]): The type of the goal. Example: QURAN_TIME.
        amount (Union[Unset, int, str]): The amount of the goal. Depending on the goal type, the amount value and format
            will be different
        duration (Union[Unset, int]): The duration of the goal in days. If it's empty it means the goal is a daily goal
            and not duration-based.
        category (Union[Unset, PutV1GoalsIdBodyCategory]): The category of the goal
    """

    type_: Union[Unset, PutV1GoalsIdBodyType] = UNSET
    amount: Union[Unset, int, str] = UNSET
    duration: Union[Unset, int] = UNSET
    category: Union[Unset, PutV1GoalsIdBodyCategory] = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_: Union[Unset, str] = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        amount: Union[Unset, int, str]
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        duration = self.duration

        category: Union[Unset, str] = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if amount is not UNSET:
            field_dict["amount"] = amount
        if duration is not UNSET:
            field_dict["duration"] = duration
        if category is not UNSET:
            field_dict["category"] = category

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: Union[Unset, PutV1GoalsIdBodyType]
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PutV1GoalsIdBodyType(_type_)

        def _parse_amount(data: object) -> Union[Unset, int, str]:
            if isinstance(data, Unset):
                return data
            return cast(Union[Unset, int, str], data)

        amount = _parse_amount(d.pop("amount", UNSET))

        duration = d.pop("duration", UNSET)

        _category = d.pop("category", UNSET)
        category: Union[Unset, PutV1GoalsIdBodyCategory]
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = PutV1GoalsIdBodyCategory(_category)

        put_v1_goals_id_body = cls(
            type_=type_,
            amount=amount,
            duration=duration,
            category=category,
        )

        return put_v1_goals_id_body
