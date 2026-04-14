from rest_framework.routers import DefaultRouter
from .views import ArticleViewSet

router = DefaultRouter()
router.register('', ArticleViewSet)   # ✅ empty string

urlpatterns = router.urls