from enum import Enum


class GetV1PreferencesResponse200DataReadingSelectedWordByWordLocale(str, Enum):
    BN = "bn"
    DE = "de"
    EN = "en"
    FA = "fa"
    FR = "fr"
    HI = "hi"
    ID = "id"
    INH = "inh"
    RU = "ru"
    TA = "ta"
    TR = "tr"
    UR = "ur"

    def __str__(self) -> str:
        return str(self.value)
