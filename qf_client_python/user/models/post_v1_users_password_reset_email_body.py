from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostV1UsersPasswordResetEmailBody")


@_attrs_define
class PostV1UsersPasswordResetEmailBody:
    """
    Attributes:
        email (str): The email to send the reset password email to. Example: test@gmail.com.
    """

    email: str

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        post_v1_users_password_reset_email_body = cls(
            email=email,
        )

        return post_v1_users_password_reset_email_body
