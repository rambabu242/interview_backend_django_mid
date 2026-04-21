from django.shortcuts import render
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer


# Deactivate Order
class DeactivateOrderView(APIView):
    def post(self, request, id, *args, **kwargs):
        # Get order safely
        order = Order.objects.filter(id=id).first()

        if not order:
            return Response(
                {"error": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Check if already inactive
        if not order.is_active:
            return Response(
                {"message": "Order already inactive"},
                status=status.HTTP_200_OK
            )

        # Deactivate order
        order.is_active = False
        order.save(update_fields=["is_active"])

        return Response(
            {"message": "Order deactivated successfully"},
            status=status.HTTP_200_OK
        )
