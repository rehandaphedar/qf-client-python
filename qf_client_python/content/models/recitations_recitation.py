from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recitations_recitation_translated_name import (
        RecitationsRecitationTranslatedName,
    )


T = TypeVar("T", bound="RecitationsRecitation")


@_attrs_define
class RecitationsRecitation:
    """
    Example:
        {'id': 1, 'reciter_name': 'AbdulBaset AbdulSamad', 'style': 'Mujawwad', 'translated_name': {'name': 'AbdulBaset
            AbdulSamad', 'language_name': 'english'}}

    Attributes:
        id (Union[Unset, int]):
        reciter_name (Union[Unset, str]):
        style (Union[Unset, str]):
        translated_name (Union[Unset, RecitationsRecitationTranslatedName]):
    """

    id: Union[Unset, int] = UNSET
    reciter_name: Union[Unset, str] = UNSET
    style: Union[Unset, str] = UNSET
    translated_name: Union[Unset, "RecitationsRecitationTranslatedName"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        reciter_name = self.reciter_name

        style = self.style

        translated_name: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.translated_name, Unset):
            translated_name = self.translated_name.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if reciter_name is not UNSET:
            field_dict["reciter_name"] = reciter_name
        if style is not UNSET:
            field_dict["style"] = style
        if translated_name is not UNSET:
            field_dict["translated_name"] = translated_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recitations_recitation_translated_name import (
            RecitationsRecitationTranslatedName,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        reciter_name = d.pop("reciter_name", UNSET)

        style = d.pop("style", UNSET)

        _translated_name = d.pop("translated_name", UNSET)
        translated_name: Union[Unset, RecitationsRecitationTranslatedName]
        if isinstance(_translated_name, Unset):
            translated_name = UNSET
        else:
            translated_name = RecitationsRecitationTranslatedName.from_dict(
                _translated_name
            )

        recitations_recitation = cls(
            id=id,
            reciter_name=reciter_name,
            style=style,
            translated_name=translated_name,
        )

        recitations_recitation.additional_properties = d
        return recitations_recitation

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
