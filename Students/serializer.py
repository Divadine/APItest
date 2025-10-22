from rest_framework.serializers import ModelSerializer
from .models import *

class Student_Serializer(ModelSerializer):

    class Meta:
        model = Student
        fields = '__all__'


class Task_Serializer(ModelSerializer):

    class Meta:
        model = Task
        fields = '__all__'

class Student_Task_Serializer(ModelSerializer):

    all_task = Task_Serializer(many=True)
    class Meta:
        model = Student
        fields = '__all__'

class Task_Data_Serializer(ModelSerializer):

    student_reference  = Student_Serializer(read_only=True)

    class Meta:
        model = Task
        fields = '__all__'

    # def create(self, validated_data):
    #     student_data = validated_data.pop('student_reference')
    #     student, created = Student.objects.get_or_create(**student_data)
    #     task = Task.objects.create(student_reference=student, **validated_data)
    #     return task
