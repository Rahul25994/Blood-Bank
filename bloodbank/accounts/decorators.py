from django.core.exceptions import PermissionDenied

def bloodbank_staff_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and (
            request.user.is_superuser or
            getattr(request.user, 'profile', None) and request.user.profile.role == 'STAFF'
        ):
            return view_func(request, *args, **kwargs)

        raise PermissionDenied

    return wrapper
