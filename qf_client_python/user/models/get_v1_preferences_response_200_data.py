from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    TypeVar,
    Union,
)

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_v1_preferences_response_200_data_audio import (
        GetV1PreferencesResponse200DataAudio,
    )
    from ..models.get_v1_preferences_response_200_data_language import (
        GetV1PreferencesResponse200DataLanguage,
    )
    from ..models.get_v1_preferences_response_200_data_quran_reader_styles import (
        GetV1PreferencesResponse200DataQuranReaderStyles,
    )
    from ..models.get_v1_preferences_response_200_data_reading import (
        GetV1PreferencesResponse200DataReading,
    )
    from ..models.get_v1_preferences_response_200_data_tafsirs import (
        GetV1PreferencesResponse200DataTafsirs,
    )
    from ..models.get_v1_preferences_response_200_data_theme import (
        GetV1PreferencesResponse200DataTheme,
    )
    from ..models.get_v1_preferences_response_200_data_translations import (
        GetV1PreferencesResponse200DataTranslations,
    )


T = TypeVar("T", bound="GetV1PreferencesResponse200Data")


@_attrs_define
class GetV1PreferencesResponse200Data:
    """
    Attributes:
        theme (Union[Unset, GetV1PreferencesResponse200DataTheme]):
        reading (Union[Unset, GetV1PreferencesResponse200DataReading]):
        quran_reader_styles (Union[Unset, GetV1PreferencesResponse200DataQuranReaderStyles]):
        translations (Union[Unset, GetV1PreferencesResponse200DataTranslations]):
        tafsirs (Union[Unset, GetV1PreferencesResponse200DataTafsirs]):
        audio (Union[Unset, GetV1PreferencesResponse200DataAudio]):
        language (Union[Unset, GetV1PreferencesResponse200DataLanguage]):
    """

    theme: Union[Unset, "GetV1PreferencesResponse200DataTheme"] = UNSET
    reading: Union[Unset, "GetV1PreferencesResponse200DataReading"] = UNSET
    quran_reader_styles: Union[
        Unset, "GetV1PreferencesResponse200DataQuranReaderStyles"
    ] = UNSET
    translations: Union[Unset, "GetV1PreferencesResponse200DataTranslations"] = UNSET
    tafsirs: Union[Unset, "GetV1PreferencesResponse200DataTafsirs"] = UNSET
    audio: Union[Unset, "GetV1PreferencesResponse200DataAudio"] = UNSET
    language: Union[Unset, "GetV1PreferencesResponse200DataLanguage"] = UNSET

    def to_dict(self) -> dict[str, Any]:
        theme: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.theme, Unset):
            theme = self.theme.to_dict()

        reading: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.reading, Unset):
            reading = self.reading.to_dict()

        quran_reader_styles: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.quran_reader_styles, Unset):
            quran_reader_styles = self.quran_reader_styles.to_dict()

        translations: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.translations, Unset):
            translations = self.translations.to_dict()

        tafsirs: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.tafsirs, Unset):
            tafsirs = self.tafsirs.to_dict()

        audio: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.audio, Unset):
            audio = self.audio.to_dict()

        language: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.language, Unset):
            language = self.language.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if theme is not UNSET:
            field_dict["theme"] = theme
        if reading is not UNSET:
            field_dict["reading"] = reading
        if quran_reader_styles is not UNSET:
            field_dict["quranReaderStyles"] = quran_reader_styles
        if translations is not UNSET:
            field_dict["translations"] = translations
        if tafsirs is not UNSET:
            field_dict["tafsirs"] = tafsirs
        if audio is not UNSET:
            field_dict["audio"] = audio
        if language is not UNSET:
            field_dict["language"] = language

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_v1_preferences_response_200_data_audio import (
            GetV1PreferencesResponse200DataAudio,
        )
        from ..models.get_v1_preferences_response_200_data_language import (
            GetV1PreferencesResponse200DataLanguage,
        )
        from ..models.get_v1_preferences_response_200_data_quran_reader_styles import (
            GetV1PreferencesResponse200DataQuranReaderStyles,
        )
        from ..models.get_v1_preferences_response_200_data_reading import (
            GetV1PreferencesResponse200DataReading,
        )
        from ..models.get_v1_preferences_response_200_data_tafsirs import (
            GetV1PreferencesResponse200DataTafsirs,
        )
        from ..models.get_v1_preferences_response_200_data_theme import (
            GetV1PreferencesResponse200DataTheme,
        )
        from ..models.get_v1_preferences_response_200_data_translations import (
            GetV1PreferencesResponse200DataTranslations,
        )

        d = dict(src_dict)
        _theme = d.pop("theme", UNSET)
        theme: Union[Unset, GetV1PreferencesResponse200DataTheme]
        if isinstance(_theme, Unset):
            theme = UNSET
        else:
            theme = GetV1PreferencesResponse200DataTheme.from_dict(_theme)

        _reading = d.pop("reading", UNSET)
        reading: Union[Unset, GetV1PreferencesResponse200DataReading]
        if isinstance(_reading, Unset):
            reading = UNSET
        else:
            reading = GetV1PreferencesResponse200DataReading.from_dict(_reading)

        _quran_reader_styles = d.pop("quranReaderStyles", UNSET)
        quran_reader_styles: Union[
            Unset, GetV1PreferencesResponse200DataQuranReaderStyles
        ]
        if isinstance(_quran_reader_styles, Unset):
            quran_reader_styles = UNSET
        else:
            quran_reader_styles = (
                GetV1PreferencesResponse200DataQuranReaderStyles.from_dict(
                    _quran_reader_styles
                )
            )

        _translations = d.pop("translations", UNSET)
        translations: Union[Unset, GetV1PreferencesResponse200DataTranslations]
        if isinstance(_translations, Unset):
            translations = UNSET
        else:
            translations = GetV1PreferencesResponse200DataTranslations.from_dict(
                _translations
            )

        _tafsirs = d.pop("tafsirs", UNSET)
        tafsirs: Union[Unset, GetV1PreferencesResponse200DataTafsirs]
        if isinstance(_tafsirs, Unset):
            tafsirs = UNSET
        else:
            tafsirs = GetV1PreferencesResponse200DataTafsirs.from_dict(_tafsirs)

        _audio = d.pop("audio", UNSET)
        audio: Union[Unset, GetV1PreferencesResponse200DataAudio]
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = GetV1PreferencesResponse200DataAudio.from_dict(_audio)

        _language = d.pop("language", UNSET)
        language: Union[Unset, GetV1PreferencesResponse200DataLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = GetV1PreferencesResponse200DataLanguage.from_dict(_language)

        get_v1_preferences_response_200_data = cls(
            theme=theme,
            reading=reading,
            quran_reader_styles=quran_reader_styles,
            translations=translations,
            tafsirs=tafsirs,
            audio=audio,
            language=language,
        )

        return get_v1_preferences_response_200_data
