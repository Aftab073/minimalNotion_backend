# import uuid
# import random
# from datetime import datetime, timedelta

# class NotionService:
    
    
#     def fetch_database_pages(self):
#         """
#         Returns hardcoded, realistic Notion-like data structures.
#         """
#         # Simulating 5 mock tasks
#         mock_data = []
#         statuses = ["Not Started", "In Progress", "Done"]
        
#         for i in range(1, 6):
#             mock_data.append({
#                 "id": str(uuid.uuid4()),  # Notion uses UUIDs
#                 "created_time": datetime.now().isoformat(),
#                 "properties": {
#                     "Name": {
#                         "title": [
#                             {"text": {"content": f"Mock Task #{i}: Important Feature"}}
#                         ]
#                     },
#                     "Status": {
#                         "select": {
#                             "name": random.choice(statuses),
#                             "color": "blue"
#                         }
#                     },
#                     "Due Date": {
#                         "date": {
#                             "start": (datetime.now() + timedelta(days=i)).strftime("%Y-%m-%d")
#                         }
#                     }
#                 }
#             })
            
#         return mock_data

#     def extract_title(self, properties):
#         """
#         Helper to extract a plain text title from Notion's complex schema.
#         (Logic remains identical to real API implementation)
#         """
#         try:
#             # We check for "Name" or "Title" keys
#             title_prop = properties.get("Name") or properties.get("Title")
#             if not title_prop:
#                 return "Untitled"
                
#             return title_prop["title"][0]["text"]["content"]
#         except (KeyError, IndexError, TypeError):
#             return "Untitled"
        
        
        
        
import requests
from django.conf import settings

class NotionService:
    BASE_URL = "https://api.notion.com/v1"
    
    def __init__(self):
        self.headers = {
            "Authorization": f"Bearer {settings.NOTION_API_KEY}",
            "Notion-Version": "2022-06-28", # Always pin API versions!
            "Content-Type": "application/json"
        }

    def fetch_database_pages(self):
        """
        Fetches all pages from the configured Notion Database.
        """
        url = f"{self.BASE_URL}/databases/{settings.NOTION_DATABASE_ID}/query"
        response = requests.post(url, headers=self.headers)
        
        if response.status_code != 200:
            raise Exception(f"Notion API Error: {response.text}")
            
        return response.json().get("results", [])

    def extract_title(self, properties):
        """
        Helper to extract a plain text title from Notion's complex schema.
        Adjust 'Name' to whatever your main column is called in Notion.
        """
        try:
            # Assumes the primary column is named "Name" or "Title"
            # In a real app, we might make this configurable
            title_prop = properties.get("Name") or properties.get("Title")
            if not title_prop:
                return "Untitled"
                
            return title_prop["title"][0]["text"]["content"]
        except (KeyError, IndexError, TypeError):
            return "Untitled"