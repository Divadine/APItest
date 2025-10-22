
from django.urls import path
from .views import * 

urlpatterns = [
    
    path('student/',StudentAPI.as_view()),
    path('student/<int:student_id>/',StudentAPI.as_view()),

    path('task/',TaskView.as_view()),
    path('task/<int:task_id>/', TaskView.as_view()),
    

]


