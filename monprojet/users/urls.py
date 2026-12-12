
from django.urls import path
#from .views import RequestPasswordResetEmailView, PasswordResetConfirmView, UserListView
from .views import RequestPasswordResetEmailView, PasswordResetConfirmView, UserListView
# On importe notre vue personnalisée depuis notre application users
#from users.views import MyTokenObtainPairView
# On importe toujours la vue de refresh par défaut
#from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # ... autres urls ...
    #path('password-reset/request/', RequestPasswordResetEmailView.as_view(), name='password-reset-request'),
    #path('password-reset/confirm/', PasswordResetConfirmView.as_view(), name='password-reset-confirm'),

    #path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    #path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('userslist/', UserListView.as_view(), name='users_list'),
]



