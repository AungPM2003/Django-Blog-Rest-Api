from rest_framework import serializers
from Blog.models import BlogModel

class BlogPostSerializer(serializers.Serializer):
    id = serializers.BigIntegerField()
    title = serializers.CharField(required=True,allow_blank=False)
    author_name = serializers.CharField(required=True,allow_blank=False)
    content = serializers.CharField(required=True,allow_blank=True)

    def create(self,validated_data):
        return BlogModel.objects.create(**validated_data)

    def update(self,instance,validated_data):
        instance.title = instance.get("title",validated_data.title)
        instance.content = instance.get("content",validated_data.content)
        instance.author_name = instance.get("author_name",validated_data.author_name)
        instance.save()
        return instance