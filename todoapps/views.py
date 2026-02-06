from rest_framework import status,serializers
from rest_framework.views import APIView
from rest_framework.response import Response

from . models import Todo
from . serializers import TodoSerializer

# Create your views here.
# CREATE
class CreateTodoView(APIView):
    def post(self,request):
        try:
            TodoSerializers = TodoSerializer(data = request.data)
            if serializers.is_valid():
               serializers.save()
               return Response(serializers.data,status=status.HTTP_201_CREATED)
            return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
         return Response({"Error":str(e)},status.HTTP_500_INTERNAL_SERVER_ERROR)


# RETRIEVE



# UPDATE



# DELETE
