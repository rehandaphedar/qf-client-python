from enum import Enum


class PutV1UsersProfileResponse200DataMessage(str, Enum):
    USER_HAS_BEEN_UPDATED_SUCCESSFULLY = "User has been updated successfully."

    def __str__(self) -> str:
        return str(self.value)
