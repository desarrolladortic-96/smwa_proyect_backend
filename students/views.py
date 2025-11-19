from rest_framework.views import APIView
from .serializers import StudentSerializer
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework import status
from .models import Student

class StudentView(APIView):

    def get(self, request, pk=None):
        if pk:
            student = get_object_or_404(Student, studentId=pk)
            serializer = StudentSerializer(student)
        else:
            students = Student.objects.all()
            serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student Created Successfully"}, status=status.HTTP_201_CREATED)
        return Response({"error": "Failed to Add Student", "details": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None):
        student = get_object_or_404(Student, studentId=pk)
        serializer = StudentSerializer(instance=student, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student Updated Successfully"}, status=status.HTTP_200_OK)
        return Response({"error": "Failed to Update Student", "details": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None):
        student = get_object_or_404(Student, studentId=pk)
        student.delete()
        return Response({"message": "Student Deleted Successfully"}, status=status.HTTP_204_NO_CONTENT)