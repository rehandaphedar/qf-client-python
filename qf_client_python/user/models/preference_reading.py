from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.preference_reading_reading_preference import (
    PreferenceReadingReadingPreference,
)
from ..models.preference_reading_selected_word_by_word_locale import (
    PreferenceReadingSelectedWordByWordLocale,
)
from ..models.preference_reading_word_by_word_content_type_item import (
    PreferenceReadingWordByWordContentTypeItem,
)
from ..models.preference_reading_word_by_word_display_item import (
    PreferenceReadingWordByWordDisplayItem,
)
from ..models.preference_reading_word_click_functionality import (
    PreferenceReadingWordClickFunctionality,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PreferenceReading")


@_attrs_define
class PreferenceReading:
    """
    Attributes:
        reading_preference (PreferenceReadingReadingPreference):  Example: translation.
        selected_word_by_word_locale (PreferenceReadingSelectedWordByWordLocale):  Example: en.
        word_click_functionality (PreferenceReadingWordClickFunctionality):  Example: play-audio.
        word_by_word_content_type (list[PreferenceReadingWordByWordContentTypeItem]):  Example: ['translation'].
        word_by_word_display (list[PreferenceReadingWordByWordDisplayItem]):  Example: ['tooltip'].
        is_reading_by_revelation_order (Union[Unset, bool]):  Example: True.
    """

    reading_preference: PreferenceReadingReadingPreference
    selected_word_by_word_locale: PreferenceReadingSelectedWordByWordLocale
    word_click_functionality: PreferenceReadingWordClickFunctionality
    word_by_word_content_type: list[PreferenceReadingWordByWordContentTypeItem]
    word_by_word_display: list[PreferenceReadingWordByWordDisplayItem]
    is_reading_by_revelation_order: Union[Unset, bool] = UNSET

    def to_dict(self) -> dict[str, Any]:
        reading_preference = self.reading_preference.value

        selected_word_by_word_locale = self.selected_word_by_word_locale.value

        word_click_functionality = self.word_click_functionality.value

        word_by_word_content_type = []
        for word_by_word_content_type_item_data in self.word_by_word_content_type:
            word_by_word_content_type_item = word_by_word_content_type_item_data.value
            word_by_word_content_type.append(word_by_word_content_type_item)

        word_by_word_display = []
        for word_by_word_display_item_data in self.word_by_word_display:
            word_by_word_display_item = word_by_word_display_item_data.value
            word_by_word_display.append(word_by_word_display_item)

        is_reading_by_revelation_order = self.is_reading_by_revelation_order

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "readingPreference": reading_preference,
                "selectedWordByWordLocale": selected_word_by_word_locale,
                "wordClickFunctionality": word_click_functionality,
                "wordByWordContentType": word_by_word_content_type,
                "wordByWordDisplay": word_by_word_display,
            }
        )
        if is_reading_by_revelation_order is not UNSET:
            field_dict["isReadingByRevelationOrder"] = is_reading_by_revelation_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reading_preference = PreferenceReadingReadingPreference(
            d.pop("readingPreference")
        )

        selected_word_by_word_locale = PreferenceReadingSelectedWordByWordLocale(
            d.pop("selectedWordByWordLocale")
        )

        word_click_functionality = PreferenceReadingWordClickFunctionality(
            d.pop("wordClickFunctionality")
        )

        word_by_word_content_type = []
        _word_by_word_content_type = d.pop("wordByWordContentType")
        for word_by_word_content_type_item_data in _word_by_word_content_type:
            word_by_word_content_type_item = PreferenceReadingWordByWordContentTypeItem(
                word_by_word_content_type_item_data
            )

            word_by_word_content_type.append(word_by_word_content_type_item)

        word_by_word_display = []
        _word_by_word_display = d.pop("wordByWordDisplay")
        for word_by_word_display_item_data in _word_by_word_display:
            word_by_word_display_item = PreferenceReadingWordByWordDisplayItem(
                word_by_word_display_item_data
            )

            word_by_word_display.append(word_by_word_display_item)

        is_reading_by_revelation_order = d.pop("isReadingByRevelationOrder", UNSET)

        preference_reading = cls(
            reading_preference=reading_preference,
            selected_word_by_word_locale=selected_word_by_word_locale,
            word_click_functionality=word_click_functionality,
            word_by_word_content_type=word_by_word_content_type,
            word_by_word_display=word_by_word_display,
            is_reading_by_revelation_order=is_reading_by_revelation_order,
        )

        return preference_reading
