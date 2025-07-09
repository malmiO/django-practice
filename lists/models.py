from django.db import models
import uuid

class TodoItem(models.Model):
    task = models.CharField(max_length=200, null=True, blank=True)
    
    uid = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.task if self.task else "No task specified"