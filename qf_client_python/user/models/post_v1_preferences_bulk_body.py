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
    from ..models.post_v1_preferences_bulk_body_audio import (
        PostV1PreferencesBulkBodyAudio,
    )
    from ..models.post_v1_preferences_bulk_body_language import (
        PostV1PreferencesBulkBodyLanguage,
    )
    from ..models.post_v1_preferences_bulk_body_quran_reader_styles import (
        PostV1PreferencesBulkBodyQuranReaderStyles,
    )
    from ..models.post_v1_preferences_bulk_body_reading import (
        PostV1PreferencesBulkBodyReading,
    )
    from ..models.post_v1_preferences_bulk_body_tafsirs import (
        PostV1PreferencesBulkBodyTafsirs,
    )
    from ..models.post_v1_preferences_bulk_body_theme import (
        PostV1PreferencesBulkBodyTheme,
    )
    from ..models.post_v1_preferences_bulk_body_translations import (
        PostV1PreferencesBulkBodyTranslations,
    )


T = TypeVar("T", bound="PostV1PreferencesBulkBody")


@_attrs_define
class PostV1PreferencesBulkBody:
    """
    Attributes:
        theme (Union[Unset, PostV1PreferencesBulkBodyTheme]):
        reading (Union[Unset, PostV1PreferencesBulkBodyReading]):
        quran_reader_styles (Union[Unset, PostV1PreferencesBulkBodyQuranReaderStyles]):
        translations (Union[Unset, PostV1PreferencesBulkBodyTranslations]):
        tafsirs (Union[Unset, PostV1PreferencesBulkBodyTafsirs]):
        audio (Union[Unset, PostV1PreferencesBulkBodyAudio]):
        language (Union[Unset, PostV1PreferencesBulkBodyLanguage]):
    """

    theme: Union[Unset, "PostV1PreferencesBulkBodyTheme"] = UNSET
    reading: Union[Unset, "PostV1PreferencesBulkBodyReading"] = UNSET
    quran_reader_styles: Union[Unset, "PostV1PreferencesBulkBodyQuranReaderStyles"] = (
        UNSET
    )
    translations: Union[Unset, "PostV1PreferencesBulkBodyTranslations"] = UNSET
    tafsirs: Union[Unset, "PostV1PreferencesBulkBodyTafsirs"] = UNSET
    audio: Union[Unset, "PostV1PreferencesBulkBodyAudio"] = UNSET
    language: Union[Unset, "PostV1PreferencesBulkBodyLanguage"] = UNSET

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
        from ..models.post_v1_preferences_bulk_body_audio import (
            PostV1PreferencesBulkBodyAudio,
        )
        from ..models.post_v1_preferences_bulk_body_language import (
            PostV1PreferencesBulkBodyLanguage,
        )
        from ..models.post_v1_preferences_bulk_body_quran_reader_styles import (
            PostV1PreferencesBulkBodyQuranReaderStyles,
        )
        from ..models.post_v1_preferences_bulk_body_reading import (
            PostV1PreferencesBulkBodyReading,
        )
        from ..models.post_v1_preferences_bulk_body_tafsirs import (
            PostV1PreferencesBulkBodyTafsirs,
        )
        from ..models.post_v1_preferences_bulk_body_theme import (
            PostV1PreferencesBulkBodyTheme,
        )
        from ..models.post_v1_preferences_bulk_body_translations import (
            PostV1PreferencesBulkBodyTranslations,
        )

        d = dict(src_dict)
        _theme = d.pop("theme", UNSET)
        theme: Union[Unset, PostV1PreferencesBulkBodyTheme]
        if isinstance(_theme, Unset):
            theme = UNSET
        else:
            theme = PostV1PreferencesBulkBodyTheme.from_dict(_theme)

        _reading = d.pop("reading", UNSET)
        reading: Union[Unset, PostV1PreferencesBulkBodyReading]
        if isinstance(_reading, Unset):
            reading = UNSET
        else:
            reading = PostV1PreferencesBulkBodyReading.from_dict(_reading)

        _quran_reader_styles = d.pop("quranReaderStyles", UNSET)
        quran_reader_styles: Union[Unset, PostV1PreferencesBulkBodyQuranReaderStyles]
        if isinstance(_quran_reader_styles, Unset):
            quran_reader_styles = UNSET
        else:
            quran_reader_styles = PostV1PreferencesBulkBodyQuranReaderStyles.from_dict(
                _quran_reader_styles
            )

        _translations = d.pop("translations", UNSET)
        translations: Union[Unset, PostV1PreferencesBulkBodyTranslations]
        if isinstance(_translations, Unset):
            translations = UNSET
        else:
            translations = PostV1PreferencesBulkBodyTranslations.from_dict(
                _translations
            )

        _tafsirs = d.pop("tafsirs", UNSET)
        tafsirs: Union[Unset, PostV1PreferencesBulkBodyTafsirs]
        if isinstance(_tafsirs, Unset):
            tafsirs = UNSET
        else:
            tafsirs = PostV1PreferencesBulkBodyTafsirs.from_dict(_tafsirs)

        _audio = d.pop("audio", UNSET)
        audio: Union[Unset, PostV1PreferencesBulkBodyAudio]
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = PostV1PreferencesBulkBodyAudio.from_dict(_audio)

        _language = d.pop("language", UNSET)
        language: Union[Unset, PostV1PreferencesBulkBodyLanguage]
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = PostV1PreferencesBulkBodyLanguage.from_dict(_language)

        post_v1_preferences_bulk_body = cls(
            theme=theme,
            reading=reading,
            quran_reader_styles=quran_reader_styles,
            translations=translations,
            tafsirs=tafsirs,
            audio=audio,
            language=language,
        )

        return post_v1_preferences_bulk_body
