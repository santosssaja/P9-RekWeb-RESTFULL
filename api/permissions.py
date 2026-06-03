from rest_framework.permissions import IsAuthenticated as DRFIsAuthenticated


class IsAuthenticated(DRFIsAuthenticated):
    """Project-level alias used by the REST framework configuration."""

