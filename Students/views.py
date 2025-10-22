from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student,Task
from .serializer import *
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from decouple import config

class StudentAPI(APIView):

    #permission_classes = [IsAuthenticated]

    def get(self,request):

        all_students = Student.objects.all()
        student_data = Student_Task_Serializer(all_students, many=True).data

        # all_student = Student.objects.all()
        # student_lst=[]
        # for s in all_student:
        #     student_dict = {
        #         "id" : s.id,
        #         "name" : s.name,
        #         "age": s.age
        #     }
        #     student_lst.append(student_dict)



        return Response(student_data)

    def post(self,request):
        
        new_student = Student(name = request.data["name"], age = request.data["age"])
        new_student.save()
        return Response("New student created")
    

    def patch(self,request,student_id):

        student_data = Student.objects.filter(id=student_id)

        student_data.update(name= request.data["name"], age = request.data["age"])

        return Response("student updated ")
    

    def delete(self,request,student_id):

        student_del_data = Student.objects.get(id=student_id)

        student_del_data.delete()

        return Response(" student data deleted")


class TaskView(APIView):


    def get(self,request,task_id=None):
        
        if task_id == None:

            all_task = Task.objects.all()

            task_data = Task_Data_Serializer(all_task, many=True).data
            
            return Response(task_data)
        
        else:

            task = Task.objects.get(id=task_id)
            task_data = Task_Data_Serializer(task).data

            return Response(task_data)



    def post(self,request):

        new_task = Task_Data_Serializer(data=request.data)

        if new_task.is_valid():
            new_task.save()

            return Response("new task added")
        
        else:

            return Response(new_task.errors)
        
    
    def patch(self,request,task_id):

        task = Task.objects.get(id=task_id)
        update_task = Task_Data_Serializer(task, data= request.data, partial=True)

        if update_task.is_valid():
            update_task.save()

            return Response(" task updated")
        
        else:
            return Response(update_task.errors)
        

    def put(self,request,task_id):

        task = Task.objects.get(id=task_id)
        update_task = Task_Data_Serializer(task, data = request.data, partial=True)

        if update_task.is_valid():
            update_task.save()

            return Response(" task updated")
        
        else:
            return Response(update_task.errors)
        

    def delete(self,request,task_id):
    
        del_student = Task.objects.get(id=task_id)

        del_student.delete()

        return Response(" student deleted ")
        
    


    
    








