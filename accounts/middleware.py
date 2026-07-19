from django.contrib.auth.models import AnonymousUser

from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError

from django.contrib.auth import get_user_model

User = get_user_model()


class JWTAuthenticationMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        access_token = request.COOKIES.get("access_token")

        if access_token:

            try:

                token = AccessToken(access_token)

                user_id = token["user_id"]

                request.user = User.objects.get(id=user_id)

            except (TokenError, User.DoesNotExist):

                request.user = AnonymousUser()

        response = self.get_response(request)

        return response