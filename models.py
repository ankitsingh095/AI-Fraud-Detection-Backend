
from django.db import models
class Transaction(models.Model):
    user_id = models.IntegerField()
    amount = models.FloatField()
    location = models.CharField(max_length=50)
    device = models.CharField(max_length=50)
    fraud_score = models.FloatField(null=True)
    is_fraud = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
