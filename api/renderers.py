from rest_framework.renderers import JSONRenderer


class APIJSONRenderer(JSONRenderer):
    def render(self, data, accepted_media_type=None, renderer_context=None):
        renderer_context = renderer_context or {}
        response = renderer_context.get("response")
        status_code = getattr(response, "status_code", 200)

        if isinstance(data, dict) and "success" in data:
            payload = data
        elif 200 <= status_code < 400:
            payload = {
                "success": True,
                "message": getattr(
                    response,
                    "api_message",
                    self._success_message(status_code),
                ),
                "data": data,
            }
        else:
            payload = {
                "success": False,
                "message": getattr(
                    response,
                    "api_message",
                    self._error_message(status_code),
                ),
                "errors": data,
            }

        return super().render(payload, accepted_media_type, renderer_context)

    @staticmethod
    def _success_message(status_code):
        if status_code == 201:
            return "Data created successfully"
        return "Request successful"

    @staticmethod
    def _error_message(status_code):
        messages = {
            400: "Validation error",
            401: "Authentication failed",
            403: "Permission denied",
            404: "Resource not found",
            405: "Method not allowed",
            409: "Delete failed",
        }
        return messages.get(status_code, "Request failed")
