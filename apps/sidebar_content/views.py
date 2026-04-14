from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Sidebar
from .serializers import SidebarSerializer

class SidebarAPIView(APIView):

    def get(self, request):
        items = Sidebar.objects.all()

        content1 = []
        content2 = []

        for i, item in enumerate(items):
            if i % 2 == 0:
                content1.append(SidebarSerializer(item).data)
            else:
                content2.append(SidebarSerializer(item).data)

        return Response({
            "content1": content1,
            "content2": content2
        })