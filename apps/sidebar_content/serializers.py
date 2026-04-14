from rest_framework import serializers
from .models import Sidebar
class SidebarSerializer(serializers.ModelSerializer):
 class Meta:
  model=Sidebar
  fields='__all__'
