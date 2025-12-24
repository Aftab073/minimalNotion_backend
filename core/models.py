from django.db import models

class NotionPage(models.Model):
    class InternalStatus(models.TextChoices):
        NEW = 'NEW', 'New'
        REVIEW = 'REVIEW', 'In Review'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'

    # Core Identity
    notion_id = models.CharField(max_length=255, unique=True, db_index=True)
    
    # Display Data (Cached from Notion)
    title = models.CharField(max_length=255, blank=True)
    notion_data = models.JSONField(default=dict) # Stores raw properties for UI flexibility
    
    # Custom Internal Fields (Our Logic)
    internal_status = models.CharField(
        max_length=20, 
        choices=InternalStatus.choices, 
        default=InternalStatus.NEW
    )
    internal_notes = models.TextField(blank=True, default='')
    
    # Metadata
    last_synced = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.internal_status})"