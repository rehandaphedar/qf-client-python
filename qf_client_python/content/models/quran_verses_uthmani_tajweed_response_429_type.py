from enum import Enum


class QuranVersesUthmaniTajweedResponse429Type(str, Enum):
    BAD_GATEWAY = "bad_gateway"
    FORBIDDEN = "forbidden"
    GATEWAY_TIMEOUT = "gateway_timeout"
    INSUFFICIENT_SCOPE = "insufficient_scope"
    INTERNAL_SERVER_ERROR = "internal_server_error"
    INVALID_PATH = "invalid_path"
    INVALID_REQUEST = "invalid_request"
    INVALID_TOKEN = "invalid_token"
    NOT_FOUND = "not_found"
    RATE_LIMIT_EXCEEDED = "rate_limit_exceeded"
    SERVICE_ERROR = "service_error"
    SERVICE_UNAVAILABLE = "service_unavailable"
    UNAUTHORIZED = "unauthorized"
    UNPROCESSABLE_ENTITY = "unprocessable_entity"

    def __str__(self) -> str:
        return str(self.value)
