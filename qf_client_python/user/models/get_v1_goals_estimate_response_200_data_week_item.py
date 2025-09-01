import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="GetV1GoalsEstimateResponse200DataWeekItem")


@_attrs_define
class GetV1GoalsEstimateResponse200DataWeekItem:
    """
    Attributes:
        date (datetime.datetime): The date of the estimated day Example: 2023-01-21T07:28:13.023Z.
        amount (Union[int, str]): The amount of the day's goal.
    """

    date: datetime.datetime
    amount: Union[int, str]

    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        amount: Union[int, str]
        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = isoparse(d.pop("date"))

        def _parse_amount(data: object) -> Union[int, str]:
            return cast(Union[int, str], data)

        amount = _parse_amount(d.pop("amount"))

        get_v1_goals_estimate_response_200_data_week_item = cls(
            date=date,
            amount=amount,
        )

        return get_v1_goals_estimate_response_200_data_week_item
