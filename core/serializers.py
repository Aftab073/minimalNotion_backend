from rest_framework import serializers
from .models import NotionPage

class NotionPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotionPage
        fields = [
            'id', 'notion_id', 'title', 'notion_data', 
            'internal_status', 'internal_notes', 'last_synced'
        ]
        read_only_fields = ['id', 'notion_id', 'title', 'notion_data', 'last_synced']