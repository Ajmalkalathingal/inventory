from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from ecommerce.inventory.models import Category,Product,ProductInventory
from ecommerce.drf.serializer import CategorySerializer,ProductInventorySerializer,ProductSerilizer

class CategoryList(APIView):

    def get(self, request):
        queryset = Category.objects.all()
        serializer = CategorySerializer(queryset, many=True)
        return Response(serializer.data)

class ProductByCategory(APIView):

    def get(self,request,query=None):
        queryset = Product.objects.filter(category__slug = query)
        serializer = ProductSerilizer(queryset,many=True)
        return Response(serializer.data)
    

class ProductInventoryByWebId(APIView):

    def get(self, request,query):
        queryset = ProductInventory.objects.filter(product__web_id=query)
        serializer = ProductInventorySerializer(queryset,many=True)
        return Response(serializer.data)