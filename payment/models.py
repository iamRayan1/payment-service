from django.db import models
import uuid
# Create your models here.

class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    order_id = models.UUIDField()
    amount = models.IntegerField()
    success = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)