import datetime
from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1UsersProfileResponse200Data")


@_attrs_define
class GetV1UsersProfileResponse200Data:
    """
    Attributes:
        id (Union[Unset, str]):
        created_at (Union[Unset, datetime.datetime]):  Example: 2022-12-06T06:16:20.229Z.
        email (Union[Unset, str]):  Example: muhajir@quran.com.
        first_name (Union[Unset, str]):  Example: Muhammad.
        last_name (Union[Unset, str]):  Example: Muhajir.
        photo_url (Union[Unset, str]):  Example: https://photos.quran.com/img/muhajir.jpg.
    """

    id: Union[Unset, str] = UNSET
    created_at: Union[Unset, datetime.datetime] = UNSET
    email: Union[Unset, str] = UNSET
    first_name: Union[Unset, str] = UNSET
    last_name: Union[Unset, str] = UNSET
    photo_url: Union[Unset, str] = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at: Union[Unset, str] = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        photo_url = self.photo_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: Union[Unset, datetime.datetime]
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        email = d.pop("email", UNSET)

        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        photo_url = d.pop("photoUrl", UNSET)

        get_v1_users_profile_response_200_data = cls(
            id=id,
            created_at=created_at,
            email=email,
            first_name=first_name,
            last_name=last_name,
            photo_url=photo_url,
        )

        return get_v1_users_profile_response_200_data
