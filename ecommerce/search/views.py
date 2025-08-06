from rest_framework.views import APIView
from ecommerce.drf.serializer import productinventorySearchSerializer
from .documents import ProductInventoryDocument
from elasticsearch_dsl import Q
from rest_framework.pagination import LimitOffsetPagination
from django.http import HttpResponse



class SearchProductInventory(APIView,LimitOffsetPagination):
    product_inventory_serializer = productinventorySearchSerializer
    search_document = ProductInventoryDocument

    def get(self,request,query=None):
        print(query,'jjjjj')
        try:
            q = Q(
                'multi_match',
                query=query,
                fields=['product.name','product.web_id','brand.name'],
                fuzziness = 'auto'
            ) & Q(
                should=[
                    Q('match',is_default=True)
                ],
                minimum_should_match=1
            )
            print(q,'jjj')
            search = self.search_document.search().query(q)
            respnse = search.execute()
            print(respnse,'rrr')

            result = self.paginate_queryset(respnse,request,view=self)
            serializer = self.product_inventory_serializer(result,many=True)
            print(serializer.data,'sss')
            return self.get_paginated_response(serializer.data)
        except Exception as e:
            return HttpResponse(e,status=500)
        
