from django.shortcuts import render
from django.http import request,JsonResponse,HttpResponse
from rest_framework.response import Response
from rest_framework import status
from Blog.serializers import BlogPostSerializer
from Blog.models import BlogModel

# Create your views here.
def blog_list(request):
    #Create or show the blog post
    if request.method == "GET":
        blogs = BlogModel.objects.all()
        serialized_data = BlogPostSerializer(blogs,many=True)
        return Response(data=serialized_data.data)
    elif request.method == "POST":
        serialized_data = BlogPostSerializer(data=request.data)
        if serialized_data.is_valid():
            serialized_data.save()
            return Response(data=serialized_data.data,status=status.HTTP_201_CREATED)
        return Response(serialized_data.errors,status=status.HTTP_400_BAD_REQUEST)


def blog_detail(request,pk):
    try:
        blog = BlogModel.objects.get(pk=pk)
    except blog.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serialized_data = BlogPostSerializer(blog)
        return Response(serialized_data.data)
    elif request.method == "PUT":
        # data = JSONParser().parse(request)
        serialized_data = BlogPostSerializer(blog,data=request.data)
        if serialized_data.is_valid():
            serialized_data.save()
            return Response(serialized_data.data)
        return Response(serialized_data.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        blog.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)