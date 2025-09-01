from enum import Enum


class GetV1PreferencesResponse200DataLanguageLanguage(str, Enum):
    AR = "ar"
    BN = "bn"
    EN = "en"
    ES = "es"
    FA = "fa"
    FR = "fr"
    ID = "id"
    IT = "it"
    MS = "ms"
    NL = "nl"
    PT = "pt"
    RU = "ru"
    SQ = "sq"
    SW = "sw"
    TH = "th"
    TR = "tr"
    UR = "ur"
    ZH = "zh"

    def __str__(self) -> str:
        return str(self.value)
