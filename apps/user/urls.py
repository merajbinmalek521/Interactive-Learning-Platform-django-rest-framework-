from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UserViewSet
from rest_framework_simplejwt.views import TokenObtainPairView
router=DefaultRouter()
router.register('users',UserViewSet)
urlpatterns=router.urls+[path('login/',TokenObtainPairView.as_view())]
