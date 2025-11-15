from django.urls import path
from .views import ChatAPIView, DeleteSessionAPIView, SessionListAPIView, SessionHistoryAPIView
from .auth_views import RegisterView, LogoutView, UserInfoView

urlpatterns = [
    path('chat/', ChatAPIView.as_view(), name = "chat-api"),
    path('register/', RegisterView.as_view(), name = "register"),
    path('logout/', LogoutView.as_view(), name = "logout"),
    path('user/', UserInfoView.as_view(), name = "user-info"),
    path('sessions/', SessionListAPIView.as_view(), name = "session-list"),
    path('history/<uuid:session_id>/', SessionHistoryAPIView.as_view(), name = "session-history"),
    path('session/<uuid:session_id>/delete/', DeleteSessionAPIView.as_view(), name = "delete-session"),
]