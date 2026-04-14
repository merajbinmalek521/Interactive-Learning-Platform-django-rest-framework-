from rest_framework import viewsets
from .models import Media
from .serializers import MediaSerializer

class MediaViewSet(viewsets.ModelViewSet):
    queryset = Media.objects.all()   # ✅ ADD THIS LINE
    serializer_class = MediaSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        media_type = self.request.query_params.get('type')

        if media_type:
            queryset = queryset.filter(type=media_type)

        return queryset