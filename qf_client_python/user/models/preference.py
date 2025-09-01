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
    from ..models.preference_audio import PreferenceAudio
    from ..models.preference_language import PreferenceLanguage
    from ..models.preference_quran_reader_styles import PreferenceQuranReaderStyles
    from ..models.preference_reading import PreferenceReading
    from ..models.preference_tafsirs import PreferenceTafsirs
    from ..models.preference_theme import PreferenceTheme
    from ..models.preference_translations import PreferenceTranslations


T = TypeVar("T", bound="Preference")


@_attrs_define
class Preference:
    """
    Attributes:
        theme (Union[Unset, PreferenceTheme]):
        reading (Union[Unset, PreferenceReading]):
        quran_reader_styles (Union[Unset, PreferenceQuranReaderStyles]):
        translations (Union[Unset, PreferenceTranslations]):
        tafsirs (Union[Unset, PreferenceTafsirs]):
        audio (Union[Unset, PreferenceAudio]):
        language (Union[Unset, PreferenceLanguage]):
    """

    theme: Union[Unset, "PreferenceTheme"] = UNSET
    reading: Union[Unset, "PreferenceReading"] = UNSET
    quran_reader_styles: Union[Unset, "PreferenceQuranReaderStyles"] = UNSET
    translations: Union[Unset, "PreferenceTranslations"] = UNSET
    tafsirs: Union[Unset, "PreferenceTafsirs"] = UNSET
    audio: Union[Unset, "PreferenceAudio"] = UNSET
    language: Union[Unset, "PreferenceLanguage"] = UNSET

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
        from ..models.preference_audio import PreferenceAudio
        from ..models.preference_language import PreferenceLanguage
        from ..models.preference_quran_reader_styles import PreferenceQuranReaderStyles
        from ..models.preference_reading import PreferenceReading
        from ..models.preference_tafsirs import PreferenceTafsirs
        from ..models.preference_theme import PreferenceTheme
        from ..models.preference_translations import PreferenceTranslations

        d = dict(src_dict)
        _theme = d.pop("theme", UNSET)
        theme: Union[Unset, PreferenceTheme]
        if isinstance(_theme, Unset):
            theme = UNSET
        else:
            theme = PreferenceTheme.from_dict(_theme)

        _reading = d.pop("reading", UNSET)
        reading: Union[Unset, PreferenceReading]
        if isinstance(_reading, Unset):
            reading = UNSET
        else:
            reading = PreferenceReading.from_dict(_reading)

        _quran_reader_styles = d.pop("quranReaderStyles", UNSET)
        quran_reader_styles: Union[Unset, PreferenceQuranReaderStyles]
        if isinstance(_quran_reader_styles, Unset):
            quran_reader_styles = UNSET
        else:
            quran_reader_styles = PreferenceQuranReaderStyles.from_dict(
                _quran_reader_styles
            )

        _translations = d.pop("translations", UNSET)
        translations: Union[Unset, PreferenceTranslations]
        if isinstance(_translations, Unset):
            translations = UNSET
        else:
            translations = PreferenceTranslations.from_dict(_translations)

        _tafsirs = d.pop("tafsirs", UNSET)
        tafsirs: Union[Unset, PreferenceTafsirs]
        if isinstance(_tafsirs, Unset):
            tafsirs = UNSET
        else:
            tafsirs = PreferenceTafsirs.from_dict(_tafsirs)

        _audio = d.pop("audio", UNSET)
        audio: Union[Unset, PreferenceAudio]
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = PreferenceAudio.from_dict(_audio)

        _language = d.pop("language", UNSET)
        language: Union[Unset, PreferenceLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = PreferenceLanguage.from_dict(_language)

        preference = cls(
            theme=theme,
            reading=reading,
            quran_reader_styles=quran_reader_styles,
            translations=translations,
            tafsirs=tafsirs,
            audio=audio,
            language=language,
        )

        return preference
