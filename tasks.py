
from celery import shared_task
from .ml import train, score
train()

@shared_task
def fraud_score_task(amount):
    s = score(amount)
    return {'score': s, 'is_fraud': s < -0.15}
