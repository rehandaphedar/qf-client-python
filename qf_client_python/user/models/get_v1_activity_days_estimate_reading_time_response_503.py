from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1ActivityDaysEstimateReadingTimeResponse503")


@_attrs_define
class GetV1ActivityDaysEstimateReadingTimeResponse503:
    """
    Attributes:
        message (Union[Unset, str]):  Example: The server is currently unable to handle the request due to a temporary
            overload or scheduled maintenance.
        type_ (Union[Unset, str]):  Example: service_unavailable.
        success (Union[Unset, bool]):
    """

    message: Union[Unset, str] = UNSET
    type_: Union[Unset, str] = UNSET
    success: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        type_ = self.type_

        success = self.success

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if type_ is not UNSET:
            field_dict["type"] = type_
        if success is not UNSET:
            field_dict["success"] = success

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        type_ = d.pop("type", UNSET)

        success = d.pop("success", UNSET)

        get_v1_activity_days_estimate_reading_time_response_503 = cls(
            message=message,
            type_=type_,
            success=success,
        )

        return get_v1_activity_days_estimate_reading_time_response_503
