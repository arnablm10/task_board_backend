# from rest_framework.routers import DefaultRouter
# from accounts.views import , LoginViewSet, LoggedInUser
# from django.urls import include, path

# router = DefaultRouter()
# router.register(r'signup', SignupViewSet, basename='sign-up')
# router.register(r'login', LoginViewSet, basename='log-in')

# urlpatterns = [
#     path('', include(router.urls)),
#     path('cur-user', LoggedInUser.as_view(), name="logged-in-user"),
# ]



from rest_framework.routers import DefaultRouter
# from rest_framework_nested import routers
from django.urls import include, path
from accounts.views import SignupViewSet, LoginViewSet, LoggedInUser, CookieTokenRefreshView, AccountViewSet, LogoutViewSet

router = DefaultRouter()

router.register(r'signup', SignupViewSet, basename='sign-up')
router.register(r'login', LoginViewSet, basename='log-in')
router.register(r'logout', LogoutViewSet, basename='log-out')
router.register(r'accounts', AccountViewSet, basename="account")
# account_router = routers.NestedDefaultRouter(router, r'accounts', lookup='account')
# account_router.register(r'set-password', SetPasswordViewSet, basename="set-password")

urlpatterns = [
    path('', include(router.urls)),
    path('cur-user', LoggedInUser.as_view(), name="logged-in-user"),
    path("token-refresh", CookieTokenRefreshView.as_view(), name="token-refresh")
]