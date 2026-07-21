from django.contrib.auth.models import AnonymousUser

from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from django.contrib.auth import get_user_model

User = get_user_model()


class JWTAuthenticationMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user = AnonymousUser()

        self._authenticate_request(request)

        response = self.get_response(request)
        self._set_access_token_cookie(response, request)
        return response

    def _authenticate_request(self, request):
        access_token = request.COOKIES.get("access_token")

        if access_token:
            user = self._authenticate_with_access_token(access_token)
            if user is not None:
                request.user = user
                return

        self._authenticate_with_refresh_token(request)

    def _authenticate_with_access_token(self, access_token):
        try:
            token = AccessToken(access_token)
            user_id = token["user_id"]
            return User.objects.get(id=user_id)
        except (TokenError, User.DoesNotExist):
            return None

    def _authenticate_with_refresh_token(self, request):
        refresh_token = request.COOKIES.get("refresh_token")

        if not refresh_token:
            return

        try:
            refresh = RefreshToken(refresh_token)
            access = refresh.access_token
            request._new_access_token = str(access)

            token = AccessToken(str(access))
            user_id = token["user_id"]
            request.user = User.objects.get(id=user_id)
        except (TokenError, User.DoesNotExist):
            request.user = AnonymousUser()

    def _set_access_token_cookie(self, response, request):
        if getattr(request, "_new_access_token", None):
            response.set_cookie(
                key="access_token",
                value=request._new_access_token,
                httponly=True,
                secure=False,
                samesite="Lax",
            )