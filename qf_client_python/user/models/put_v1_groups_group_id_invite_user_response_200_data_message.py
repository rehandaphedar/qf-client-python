from enum import Enum


class PutV1GroupsGroupIdInviteUserResponse200DataMessage(str, Enum):
    USER_HAS_BEEN_INVITED_SUCCESSFULLY = "User has been invited successfully."

    def __str__(self) -> str:
        return str(self.value)
