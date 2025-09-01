from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IntrospectOauth2TokenResponse400")


@_attrs_define
class IntrospectOauth2TokenResponse400:
    """Error

    Attributes:
        error (Union[Unset, str]): Error code Example: invalid_client.
        error_debug (Union[Unset, str]): Error Debug Information

            Only available in dev mode.
        error_description (Union[Unset, str]): Human-readable ASCII text providing additional information about the
            error Example: Client authentication failed (e.g., unknown client, no client authentication included, or
            unsupported authentication method). The requested OAuth 2.0 Client does not exist..
        error_hint (Union[Unset, str]): Error Hint

            Helps the user identify the error cause. Example: The redirect URL is not allowed..
        status_code (Union[Unset, int]): HTTP Status Code Example: 401.
    """

    error: Union[Unset, str] = UNSET
    error_debug: Union[Unset, str] = UNSET
    error_description: Union[Unset, str] = UNSET
    error_hint: Union[Unset, str] = UNSET
    status_code: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        error_debug = self.error_debug

        error_description = self.error_description

        error_hint = self.error_hint

        status_code = self.status_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if error_debug is not UNSET:
            field_dict["error_debug"] = error_debug
        if error_description is not UNSET:
            field_dict["error_description"] = error_description
        if error_hint is not UNSET:
            field_dict["error_hint"] = error_hint
        if status_code is not UNSET:
            field_dict["status_code"] = status_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = d.pop("error", UNSET)

        error_debug = d.pop("error_debug", UNSET)

        error_description = d.pop("error_description", UNSET)

        error_hint = d.pop("error_hint", UNSET)

        status_code = d.pop("status_code", UNSET)

        introspect_oauth_2_token_response_400 = cls(
            error=error,
            error_debug=error_debug,
            error_description=error_description,
            error_hint=error_hint,
            status_code=status_code,
        )

        introspect_oauth_2_token_response_400.additional_properties = d
        return introspect_oauth_2_token_response_400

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
