from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1UsersConfirmationEmailResponse200Data")


@_attrs_define
class PostV1UsersConfirmationEmailResponse200Data:
    """ """

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        post_v1_users_confirmation_email_response_200_data = cls()

        return post_v1_users_confirmation_email_response_200_data
