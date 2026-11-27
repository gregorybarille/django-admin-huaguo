"""Demo only: log every request in as the seeded admin user, for screenshots."""
from django.contrib.auth import get_user_model


def middleware(get_response):
    def inner(request):
        request.user = get_user_model().objects.get(username="admin")
        return get_response(request)

    return inner
