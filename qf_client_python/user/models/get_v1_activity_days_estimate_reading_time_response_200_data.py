from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetV1ActivityDaysEstimateReadingTimeResponse200Data")


@_attrs_define
class GetV1ActivityDaysEstimateReadingTimeResponse200Data:
    """
    Attributes:
        seconds (int): The number of seconds it would take on average to read the range of Ayahs. Example: 66.8.
    """

    seconds: int

    def to_dict(self) -> dict[str, Any]:
        seconds = self.seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "seconds": seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        seconds = d.pop("seconds")

        get_v1_activity_days_estimate_reading_time_response_200_data = cls(
            seconds=seconds,
        )

        return get_v1_activity_days_estimate_reading_time_response_200_data
