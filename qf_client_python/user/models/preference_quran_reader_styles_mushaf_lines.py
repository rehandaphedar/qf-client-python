from enum import Enum


class PreferenceQuranReaderStylesMushafLines(str, Enum):
    VALUE_0 = "15_lines"
    VALUE_1 = "16_lines"

    def __str__(self) -> str:
        return str(self.value)
