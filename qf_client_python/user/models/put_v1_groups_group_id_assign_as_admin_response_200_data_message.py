from enum import Enum


class PutV1GroupsGroupIdAssignAsAdminResponse200DataMessage(str, Enum):
    USER_HAS_BEEN_ASSIGNED_AS_AN_ADMIN_SUCCESSFULLY = (
        "User has been assigned as an admin successfully."
    )

    def __str__(self) -> str:
        return str(self.value)
