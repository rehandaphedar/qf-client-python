from enum import Enum


class GetV1PreferencesResponse200DataQuranReaderStylesMushafLines(str, Enum):
    VALUE_0 = "15_lines"
    VALUE_1 = "16_lines"

    def __str__(self) -> str:
        return str(self.value)
