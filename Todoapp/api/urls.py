from django.urls import path 
from .views import TodoList, TodoDetail, LoginView,RegisterView

urlpatterns = [
    path('todo/',TodoList.as_view()),
    path('todo/<int:pk>/', TodoDetail.as_view()),
    path('login/', LoginView.as_view()),
    path('signup/', RegisterView.as_view())
]