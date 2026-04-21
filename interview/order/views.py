from django.shortcuts import render
from rest_framework import 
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

class OrderTagsView(APIView):
    def get(self, request, id, *args, **kwargs):
        try:
            order = Order.objects.prefetch_related("tags").get(id=id)
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=status.HTTP_404_NOT_FOUND)

        tags = order.tags.all().values("id", "name")

        return Response(list(tags), status=200)
