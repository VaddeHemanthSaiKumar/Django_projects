from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Travels
from .serializer import TravelsSerializer
# Create your views here.
@api_view(['GET','post'])
def index(request):
    if request.method == 'GET':
        a = Travels.objects.all()
        serializer = TravelsSerializer(a, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = TravelsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        