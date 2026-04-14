from django.contrib import admin
from django.urls import path,include
from django.views.generic import TemplateView
urlpatterns=[
path('admin/',admin.site.urls),
path('api/user/',include('apps.user.urls')),
path('api/article/',include('apps.article.urls')),
path('api/multimedia/',include('apps.multimedia.urls')),
path('api/sidebar/',include('apps.sidebar_content.urls')),
path('',TemplateView.as_view(template_name='index.html'))
]
