from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetOidcUserInfoResponse200")


@_attrs_define
class GetOidcUserInfoResponse200:
    """OpenID Connect Userinfo

    Attributes:
        email (Union[Unset, str]): End-User's preferred e-mail address. Its value MUST conform to the RFC 5322 [RFC5322]
            addr-spec syntax. The RP MUST NOT rely upon this value being unique, as discussed in Section 5.7. Example:
            john.doe@example.com.
        first_name (Union[Unset, str]): Given name(s) or first name(s) of the End-User. Note that in some cultures,
            people can have multiple given names; all can be present, with the names being separated by space characters.
            Example: John.
        last_name (Union[Unset, str]): Surname(s) or last name(s) of the End-User. Note that in some cultures, people
            can have multiple family names or no family name; all can be present, with the names being separated by space
            characters. Example: Doe.
    """

    email: Union[Unset, str] = UNSET
    first_name: Union[Unset, str] = UNSET
    last_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        get_oidc_user_info_response_200 = cls(
            email=email,
            first_name=first_name,
            last_name=last_name,
        )

        get_oidc_user_info_response_200.additional_properties = d
        return get_oidc_user_info_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
