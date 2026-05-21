from django.shortcuts import render
from django.http import request,JsonResponse,HttpResponse
from rest_framework.parsers import JSONParser
from Blog.serializers import BlogPostSerializer
from Blog.models import BlogModel

# Create your views here.
def blog_list(request):
    #Create or show the blog post
    if request.method == "GET":
        blogs = BlogModel.objects.all()
        serialized_data = BlogPostSerializer(blogs,many=True)
        return JsonResponse(serialized_data.data,safe=False)
    elif request.method == "POST":
        data = JSONParser().parse(request)
        serialized_data = BlogPostSerializer(data=data)
        if serialized_data.is_valid():
            serialized_data.save()
            return JsonResponse(serialized_data.data,status=201)
        return JsonResponse(serialized_data.errors,status=400)


def blog_detail(request,pk):
    try:
        blog = BlogModel.objects.get(pk=pk)
    except blog.DoesNotExist:
        return HttpResponse(status=404)

    if request.method == "GET":
        serialized_data = BlogPostSerializer(blog)
        return JsonResponse(serialized_data.data)
    elif request.method == "PUT":
        data = JSONParser().parse(request)
        serialized_data = BlogPostSerializer(blog,data=data)
        if serialized_data.is_valid():
            serialized_data.save()
            return JsonResponse(serialized_data.data)
        return JsonResponse(serialized_data.errors,status=400)
    elif request.method == "DELETE":
        blog.delete()
        
        return HttpResponse(status=204)