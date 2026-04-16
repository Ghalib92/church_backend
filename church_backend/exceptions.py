from rest_framework import status
from rest_framework.exceptions import ErrorDetail
from rest_framework.views import exception_handler


def _serialize_errors(data):
    if isinstance(data, list):
        return [_serialize_errors(item) for item in data]
    if isinstance(data, dict):
        return {key: _serialize_errors(value) for key, value in data.items()}
    if isinstance(data, ErrorDetail):
        return str(data)
    return data


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return response

    message = "Request failed"
    if response.status_code == status.HTTP_400_BAD_REQUEST:
        message = "Validation error"
    elif response.status_code == status.HTTP_401_UNAUTHORIZED:
        message = "Authentication failed"
    elif response.status_code == status.HTTP_403_FORBIDDEN:
        message = "You do not have permission to perform this action"
    elif response.status_code == status.HTTP_404_NOT_FOUND:
        message = "Resource not found"

    errors = _serialize_errors(response.data)
    response.data = {
        "status": "error",
        "message": message,
        "errors": errors,
    }
    return response
