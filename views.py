
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Transaction
from .tasks import fraud_score_task

class TransactionAPIView(APIView):
    def post(self, request):
        amount = float(request.data['amount'])
        async_result = fraud_score_task.delay(amount)
        result = async_result.get(timeout=10)
        txn = Transaction.objects.create(
            user_id=request.data['user_id'],
            amount=amount,
            location=request.data['location'],
            device=request.data['device'],
            fraud_score=result['score'],
            is_fraud=result['is_fraud']
        )
        return Response({
            "transaction_id": txn.id,
            **result
        })
