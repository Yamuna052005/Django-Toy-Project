from django.contrib.auth.models import AnonymousUser
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken, TokenError


class StoreAuthentication:
    """Keep browser tokens in the server-side Django session."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Django admin uses its own login. API clients send a Bearer header.
        if not request.path.startswith(('/admin/', '/api/')):
            request.user = AnonymousUser()
            if 'refresh' in request.session:
                try:
                    try:
                        token = AccessToken(request.session['access'])
                    except TokenError:
                        refresh = RefreshToken(request.session['refresh'])
                        token = refresh.access_token
                        request.session['access'] = str(token)
                    request.user = JWTAuthentication().get_user(token)
                except (TokenError, AuthenticationFailed):
                    request.session.flush()
        return self.get_response(request)
