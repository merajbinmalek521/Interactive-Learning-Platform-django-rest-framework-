from django.urls import path
from .views import SidebarAPIView

urlpatterns = [
    path('', SidebarAPIView.as_view()),
]