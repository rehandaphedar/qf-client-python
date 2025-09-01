from enum import Enum


class Oauth2AuthorizeResponseType(str, Enum):
    CODE = "code"
    CODE_TOKEN = "code token"
    ID_TOKEN = "id_token"
    TOKEN = "token"

    def __str__(self) -> str:
        return str(self.value)
