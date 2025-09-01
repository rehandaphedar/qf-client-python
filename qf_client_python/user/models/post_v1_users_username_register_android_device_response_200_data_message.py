from enum import Enum


class PostV1UsersUsernameRegisterAndroidDeviceResponse200DataMessage(str, Enum):
    ANDROID_DEVICE_ADDED_SUCCESSFULLY = "Android device added successfully"

    def __str__(self) -> str:
        return str(self.value)
