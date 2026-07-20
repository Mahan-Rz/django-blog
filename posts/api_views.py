from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Post
from .serializers import PostSerializer, CommentSerializer

@api_view(["GET"])
def post_list_api(request):

    posts = Post.objects.all()

    serializer = PostSerializer(
        posts,
        many=True
    )

    return Response(serializer.data)

@api_view(["GET"])
def post_detail_api(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    serializer = PostSerializer(post)

    return Response(serializer.data)

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_post_api(request):

    serializer = PostSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save(
            user=request.user
        )
        

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
      
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_comment_api(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    serializer = CommentSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save(
            user=request.user,
            post=post
        )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )