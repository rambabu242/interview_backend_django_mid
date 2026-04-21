from django.shortcuts import render
from rest_framework import generics
from rest_framework import status
from django.utils.dateparse import parse_date

from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer


class OrdersBetweenDatesView(APIView):
    def get(self, request, *args, **kwargs):
        start_date = request.query_params.get("start_date")
        end_date = request.query_params.get("embargo_date")

        if not start_date or not end_date:
            return Response(
                {"error": "start_date and embargo_date are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        start = parse_date(start_date)
        end = parse_date(end_date)

        if not start or not end:
            return Response(
                {"error": "Invalid date format"},
                status=status.HTTP_400_BAD_REQUEST
            )

        orders = Order.objects.filter(
            created_at__gte=start,
            created_at__lte=end
        )

        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
