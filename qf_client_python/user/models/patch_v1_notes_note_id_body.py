from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchV1NotesNoteIdBody")


@_attrs_define
class PatchV1NotesNoteIdBody:
    """
    Attributes:
        body (str): The main content of the note, must be between the specified minimum and maximum length. Example:
            This is a sample note body..
        save_to_qr (Union[Unset, bool]): Indicates whether the updated note should be saved to the QuranReflect,
            defaults to false. Default: False.
    """

    body: str
    save_to_qr: Union[Unset, bool] = False

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        save_to_qr = self.save_to_qr

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )
        if save_to_qr is not UNSET:
            field_dict["saveToQR"] = save_to_qr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body = d.pop("body")

        save_to_qr = d.pop("saveToQR", UNSET)

        patch_v1_notes_note_id_body = cls(
            body=body,
            save_to_qr=save_to_qr,
        )

        return patch_v1_notes_note_id_body
