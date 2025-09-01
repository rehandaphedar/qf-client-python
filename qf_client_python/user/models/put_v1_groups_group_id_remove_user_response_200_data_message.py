from enum import Enum


class PutV1GroupsGroupIdRemoveUserResponse200DataMessage(str, Enum):
    USER_HAS_BEEN_REMOVED_SUCCESSFULLY = "User has been removed successfully."

    def __str__(self) -> str:
        return str(self.value)
