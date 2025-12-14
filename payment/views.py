from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PaymentSerializer
import requests

# Create your views here.


class PaymentCreateView(APIView):

    def post(self, request):
        callback_url = request.data.get("callback_url")
        serializer = PaymentSerializer(data={"order_id": request.data.get("order_id"),"amount": request.data.get("amount"),})

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        payment = serializer.save()

        payment.success = True
        payment.save()

        payload = {"order_id": str(payment.order_id),"success": payment.success}

        try:
            requests.post(callback_url, json=payload, timeout=5)
        except requests.exceptions.RequestException:
            pass  


        return Response(PaymentSerializer(payment).data,status=status.HTTP_201_CREATED)
