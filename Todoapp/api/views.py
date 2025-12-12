from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework import status,generics,viewsets
from rest_framework.request import Request
from rest_framework.response import Response
from .models import Todo
from .serializers import TodoSerialzers, UserSerializer
from django.contrib.auth import login,authenticate,logout
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.parsers import FormParser,JSONParser,MultiPartParser

class RegisterView(APIView):
    authentication_classes=[]
    permission_classes=[]
    # parser_classes = [MultiPartParser,FormParser,JSONParser]
    def post(self,req:Request):
        userserl = UserSerializer(data=req.data)
        if userserl.is_valid():
            userserl.save()
            return Response(userserl.data, status=status.HTTP_201_CREATED)
        
        return Response(userserl.errors, status=status.HTTP_400_BAD_REQUEST)
    

class LoginView(APIView):
    authentication_classes=[]
    permission_classes =[]
    def post(self,req:Request):
        username = req.data['username']
        password = req.data['password']
        print((username,password))
        user = User.objects.filter(username=username).first()
        if user is None:
            raise AuthenticationFailed("User not Found.")
        
        if not user.check_password(password):
            raise AuthenticationFailed("Password Incorrect.")
        
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request=req, user=user)
            print("user is login")
        
        refresh = RefreshToken.for_user(user=user)
        return Response({
            'message':'login successful',
            'access-token': str(refresh.access_token),
            'refresh-token': str(refresh)
        },
        status=status.HTTP_202_ACCEPTED)



class TodoCreateListView(generics.ListCreateAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerialzers
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

class TodoUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerialzers
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]




class TodoList(APIView):
    def get(self,req:Request):
        todos = Todo.objects.all()
        serl = TodoSerialzers(todos, many=True)
        return Response(serl.data)
    
    def post(self, req:Request):
        serl = TodoSerialzers(data=req.data)
        if serl.is_valid():
            serl.save()
            return Response(serl.data, status=status.HTTP_201_CREATED)
        return Response(serl.errors, status=status.HTTP_400_BAD_REQUEST)
    

class TodoDetail(APIView):
    def get(self,req:Request,pk):
        todo = Todo.objects.get(pk=pk)
        if todo is None:
            return Response({"msg":"Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serl = TodoSerialzers(todo)
        return Response(serl.data)
    
    def put(self,req:Request,pk):
        todo = Todo.objects.get(pk=pk)
        if todo is None:
            return Response({"msg":"Not Found"}, status=status.HTTP_404_NOT_FOUND)
        serl = TodoSerialzers(todo, data=req.data)
        if serl.is_valid():
            serl.save()
            return Response(serl.data)
        return Response(serl.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, req:Request, pk):
        todo = Todo.objects.get(pk)
        if todo is None:
            return Response({"msg":"Not Found"}, status=status.HTTP_404_NOT_FOUND)
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)