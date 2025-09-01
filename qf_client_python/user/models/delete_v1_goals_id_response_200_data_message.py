from enum import Enum


class DeleteV1GoalsIdResponse200DataMessage(str, Enum):
    GOAL_DELETED = "goal deleted"

    def __str__(self) -> str:
        return str(self.value)
