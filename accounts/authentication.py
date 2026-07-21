from django.contrib.auth import get_user_model

from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

User = get_user_model()


class CookieJWTAuthentication(JWTAuthentication):

    def authenticate(self, request):
        access_token = request.COOKIES.get("access_token")

        if access_token is None:
            return self._authenticate_with_refresh(request)

        try:
            validated_token = self.get_validated_token(access_token)
        except InvalidToken:
            return self._authenticate_with_refresh(request)

        try:
            user = self.get_user(validated_token)
        except User.DoesNotExist:
            return None

        return (user, validated_token)

    def _authenticate_with_refresh(self, request):
        refresh_token = request.COOKIES.get("refresh_token")

        if refresh_token is None:
            return None

        try:
            refresh = RefreshToken(refresh_token)
            access = refresh.access_token
            validated_token = AccessToken(str(access))
            user = self.get_user(validated_token)
            request._new_access_token = str(access)
            return (user, validated_token)
        except (TokenError, User.DoesNotExist, InvalidToken):
            return None