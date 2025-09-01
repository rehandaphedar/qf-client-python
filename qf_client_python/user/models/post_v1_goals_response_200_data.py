from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1GoalsResponse200Data")


@_attrs_define
class PostV1GoalsResponse200Data:
    """
    Attributes:
        id (str): The id of the goal. Example: cmeswvesr000dd294e5u7h75y.
    """

    id: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        post_v1_goals_response_200_data = cls(
            id=id,
        )

        return post_v1_goals_response_200_data
