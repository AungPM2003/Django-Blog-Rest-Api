from django.urls import path
from Blog.views import blog_detail,blog_list
urlpatterns = [
    path("blog/",blog_list,name="blogList"),
    path("blog/<int:pk>/",blog_detail,name="blogDetail")

]