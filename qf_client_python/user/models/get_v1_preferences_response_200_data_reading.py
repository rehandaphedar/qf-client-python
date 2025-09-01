from collections.abc import Mapping
from typing import (
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..models.get_v1_preferences_response_200_data_reading_reading_preference import (
    GetV1PreferencesResponse200DataReadingReadingPreference,
)
from ..models.get_v1_preferences_response_200_data_reading_selected_word_by_word_locale import (
    GetV1PreferencesResponse200DataReadingSelectedWordByWordLocale,
)
from ..models.get_v1_preferences_response_200_data_reading_word_by_word_content_type_item import (
    GetV1PreferencesResponse200DataReadingWordByWordContentTypeItem,
)
from ..models.get_v1_preferences_response_200_data_reading_word_by_word_display_item import (
    GetV1PreferencesResponse200DataReadingWordByWordDisplayItem,
)
from ..models.get_v1_preferences_response_200_data_reading_word_click_functionality import (
    GetV1PreferencesResponse200DataReadingWordClickFunctionality,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetV1PreferencesResponse200DataReading")


@_attrs_define
class GetV1PreferencesResponse200DataReading:
    """
    Attributes:
        reading_preference (GetV1PreferencesResponse200DataReadingReadingPreference):  Example: translation.
        selected_word_by_word_locale (GetV1PreferencesResponse200DataReadingSelectedWordByWordLocale):  Example: en.
        word_click_functionality (GetV1PreferencesResponse200DataReadingWordClickFunctionality):  Example: play-audio.
        word_by_word_content_type (list[GetV1PreferencesResponse200DataReadingWordByWordContentTypeItem]):  Example:
            ['translation'].
        word_by_word_display (list[GetV1PreferencesResponse200DataReadingWordByWordDisplayItem]):  Example: ['tooltip'].
        is_reading_by_revelation_order (Union[Unset, bool]):  Example: True.
    """

    reading_preference: GetV1PreferencesResponse200DataReadingReadingPreference
    selected_word_by_word_locale: (
        GetV1PreferencesResponse200DataReadingSelectedWordByWordLocale
    )
    word_click_functionality: (
        GetV1PreferencesResponse200DataReadingWordClickFunctionality
    )
    word_by_word_content_type: list[
        GetV1PreferencesResponse200DataReadingWordByWordContentTypeItem
    ]
    word_by_word_display: list[
        GetV1PreferencesResponse200DataReadingWordByWordDisplayItem
    ]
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
        reading_preference = GetV1PreferencesResponse200DataReadingReadingPreference(
            d.pop("readingPreference")
        )

        selected_word_by_word_locale = (
            GetV1PreferencesResponse200DataReadingSelectedWordByWordLocale(
                d.pop("selectedWordByWordLocale")
            )
        )

        word_click_functionality = (
            GetV1PreferencesResponse200DataReadingWordClickFunctionality(
                d.pop("wordClickFunctionality")
            )
        )

        word_by_word_content_type = []
        _word_by_word_content_type = d.pop("wordByWordContentType")
        for word_by_word_content_type_item_data in _word_by_word_content_type:
            word_by_word_content_type_item = (
                GetV1PreferencesResponse200DataReadingWordByWordContentTypeItem(
                    word_by_word_content_type_item_data
                )
            )

            word_by_word_content_type.append(word_by_word_content_type_item)

        word_by_word_display = []
        _word_by_word_display = d.pop("wordByWordDisplay")
        for word_by_word_display_item_data in _word_by_word_display:
            word_by_word_display_item = (
                GetV1PreferencesResponse200DataReadingWordByWordDisplayItem(
                    word_by_word_display_item_data
                )
            )

            word_by_word_display.append(word_by_word_display_item)

        is_reading_by_revelation_order = d.pop("isReadingByRevelationOrder", UNSET)

        get_v1_preferences_response_200_data_reading = cls(
            reading_preference=reading_preference,
            selected_word_by_word_locale=selected_word_by_word_locale,
            word_click_functionality=word_click_functionality,
            word_by_word_content_type=word_by_word_content_type,
            word_by_word_display=word_by_word_display,
            is_reading_by_revelation_order=is_reading_by_revelation_order,
        )

        return get_v1_preferences_response_200_data_reading
