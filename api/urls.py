from django.urls import path
from .views import TodoListCreate
from . import views


urlpatterns = [

    path('/todos/', TodoListCreate.as_view(), name='list'),
    path('/todos/<int:pk>', views.TodoRetrieveUpdateDestroy.as_view()),
    path('/todos/<int:pk>/complete', views.TodoToggleComplete.as_view()),
    path('/signup/', views.signup, name='signup'),
    path('/login/', views.login, name='login'),
]