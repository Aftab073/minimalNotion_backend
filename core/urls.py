from django.urls import path
from .views import SyncNotionView, PageListView, PageUpdateView

urlpatterns = [
    path('sync/', SyncNotionView.as_view(), name='sync-notion'),
    path('pages/', PageListView.as_view(), name='list-pages'),
    path('pages/<str:notion_id>/', PageUpdateView.as_view(), name='update-page'),
]