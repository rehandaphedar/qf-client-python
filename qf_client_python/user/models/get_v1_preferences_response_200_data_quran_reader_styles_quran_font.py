from enum import Enum


class GetV1PreferencesResponse200DataQuranReaderStylesQuranFont(str, Enum):
    CODE_V1 = "code_v1"
    CODE_V2 = "code_v2"
    QPC_UTHMANI_HAFS = "qpc_uthmani_hafs"
    TAJWEED = "tajweed"
    TAJWEED_V4 = "tajweed_v4"
    TEXT_INDOPAK = "text_indopak"
    TEXT_UTHMANI = "text_uthmani"

    def __str__(self) -> str:
        return str(self.value)
