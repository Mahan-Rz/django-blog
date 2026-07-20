from datetime import timedelta

from django.http import HttpResponse
from django.test import RequestFactory, TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone

from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

from .middleware import JWTAuthenticationMiddleware

User = get_user_model()


class JWTAuthenticationMiddlewareTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(username="testuser", password="secret123")

    def test_valid_access_token_authenticates_user(self):
        access_token = AccessToken.for_user(self.user)

        def get_response(request):
            return HttpResponse(status=200)

        request = self.factory.get("/some-url/")
        request.COOKIES["access_token"] = str(access_token)

        middleware = JWTAuthenticationMiddleware(get_response)
        response = middleware(request)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(request.user.is_authenticated)
        self.assertEqual(request.user.id, self.user.id)

    def test_expired_access_token_with_valid_refresh_token_issues_new_access_token(self):
        expired_access_token = AccessToken.for_user(self.user)
        expired_access_token["exp"] = int((timezone.now() - timedelta(minutes=1)).timestamp())
        refresh = RefreshToken.for_user(self.user)

        def get_response(request):
            return HttpResponse(status=200)

        request = self.factory.get("/some-url/")
        request.COOKIES["access_token"] = str(expired_access_token)
        request.COOKIES["refresh_token"] = str(refresh)

        middleware = JWTAuthenticationMiddleware(get_response)
        response = middleware(request)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(request.user.is_authenticated)
        self.assertEqual(request.user.id, self.user.id)
        self.assertIn("access_token", response.cookies)

    def test_invalid_or_missing_refresh_token_keeps_user_anonymous(self):
        access_token = AccessToken.for_user(self.user)
        access_token["exp"] = int((timezone.now() - timedelta(minutes=1)).timestamp())

        def get_response(request):
            return HttpResponse(status=200)

        request = self.factory.get("/some-url/")
        request.COOKIES["access_token"] = str(access_token)

        middleware = JWTAuthenticationMiddleware(get_response)
        response = middleware(request)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(request.user.is_authenticated)
        self.assertNotIn("access_token", response.cookies)
