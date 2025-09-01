from enum import Enum


class PutV1UsersNotificationsSettingIdResponse200DataMessage(str, Enum):
    NOTIFICATION_SETTINGS_HAVE_BEEN_UPDATED_SUCCESSFULLY = (
        "Notification settings have been updated successfully"
    )

    def __str__(self) -> str:
        return str(self.value)
