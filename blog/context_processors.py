from .models import Profile

def profile_for_user(request):
    profile = None
    if request.user.is_authenticated:
        try:
            profile = Profile.objects.get(user123=request.user)
        except Profile.DoesNotExist:
            profile = None
    return {'profile': profile}
