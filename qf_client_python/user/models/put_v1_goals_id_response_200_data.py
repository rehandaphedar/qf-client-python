from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PutV1GoalsIdResponse200Data")


@_attrs_define
class PutV1GoalsIdResponse200Data:
    """ """

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        put_v1_goals_id_response_200_data = cls()

        return put_v1_goals_id_response_200_data
