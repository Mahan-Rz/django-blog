from rest_framework import serializers
from .models import Post , Comment


class PostSerializer(serializers.ModelSerializer):

    class Meta:
        model = Post
        fields = "__all__"

        read_only_fields = (
            "user",
            "created_at",
        )

class CommentSerializer(serializers.ModelSerializer):

    user = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = Comment
        fields = [
            "id",
            "content",
            "user",
            "created_at",
        ]