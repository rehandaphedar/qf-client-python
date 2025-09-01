from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.oauth_2_token_exchange_body_grant_type import (
    Oauth2TokenExchangeBodyGrantType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="Oauth2TokenExchangeBody")


@_attrs_define
class Oauth2TokenExchangeBody:
    """
    Attributes:
        grant_type (Oauth2TokenExchangeBodyGrantType): The grant type of the token request
        client_id (Union[Unset, str]): The client identifier issued to the client during the registration process
            Example: quran-demo.
        code (Union[Unset, str]): The authorization code received from the authorization server Example: 180ezHATHWKTe-
            NoCx.
        redirect_uri (Union[Unset, str]): The redirect URI used in the initial authorization request Example:
            https://oauth2-client-example.quran.foundation/callback.
        refresh_token (Union[Unset, str]): The refresh token issued to the client Example:
            ptDH6OdENVk3zY4LVxts90whTFgi6dVn9_wVekNyPmc.RZQ6JuoTlw8Zz38sJZvvJumqdNXuDxj6l3MzcK0.
        scope (Union[Unset, str]): The scope of the access request Example: openid offline collection bookmark
            reading_session preference user.
    """

    grant_type: Oauth2TokenExchangeBodyGrantType
    client_id: Union[Unset, str] = UNSET
    code: Union[Unset, str] = UNSET
    redirect_uri: Union[Unset, str] = UNSET
    refresh_token: Union[Unset, str] = UNSET
    scope: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grant_type = self.grant_type.value

        client_id = self.client_id

        code = self.code

        redirect_uri = self.redirect_uri

        refresh_token = self.refresh_token

        scope = self.scope

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grant_type": grant_type,
            }
        )
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if code is not UNSET:
            field_dict["code"] = code
        if redirect_uri is not UNSET:
            field_dict["redirect_uri"] = redirect_uri
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        grant_type = Oauth2TokenExchangeBodyGrantType(d.pop("grant_type"))

        client_id = d.pop("client_id", UNSET)

        code = d.pop("code", UNSET)

        redirect_uri = d.pop("redirect_uri", UNSET)

        refresh_token = d.pop("refresh_token", UNSET)

        scope = d.pop("scope", UNSET)

        oauth_2_token_exchange_body = cls(
            grant_type=grant_type,
            client_id=client_id,
            code=code,
            redirect_uri=redirect_uri,
            refresh_token=refresh_token,
            scope=scope,
        )

        oauth_2_token_exchange_body.additional_properties = d
        return oauth_2_token_exchange_body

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
