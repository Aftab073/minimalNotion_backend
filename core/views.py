from rest_framework.views import APIView
from rest_framework.generics import ListAPIView, UpdateAPIView
from rest_framework.response import Response
from rest_framework import status

from .models import NotionPage
from .serializers import NotionPageSerializer
from .services.notion import NotionService

class SyncNotionView(APIView):
    """
    Trigger a sync from Notion to local DB.
    Refreshes cache, preserves internal fields.
    """
    def post(self, request):
        service = NotionService()
        try:
            pages = service.fetch_database_pages()
            synced_count = 0
            
            for page in pages:
                notion_id = page['id']
                properties = page.get('properties', {})
                title = service.extract_title(properties)
                
                # Update cache, create if missing
                NotionPage.objects.update_or_create(
                    notion_id=notion_id,
                    defaults={
                        'title': title,
                        'notion_data': properties
                        # internal_status/notes are NOT touched here
                    }
                )
                synced_count += 1
                
            return Response(
                {"status": "success", "synced": synced_count}, 
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class PageListView(ListAPIView):
    """
    Returns combined data: Notion Cache + Internal Fields
    """
    queryset = NotionPage.objects.all().order_by('-last_synced')
    serializer_class = NotionPageSerializer

class PageUpdateView(UpdateAPIView):
    """
    Allows updating ONLY internal status/notes.
    """
    queryset = NotionPage.objects.all()
    serializer_class = NotionPageSerializer
    lookup_field = 'notion_id' # We use the Notion ID in the URL for clarity