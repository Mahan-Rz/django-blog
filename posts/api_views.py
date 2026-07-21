from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Post, Like
from .serializers import PostSerializer, CommentSerializer
from accounts.authentication import CookieJWTAuthentication
from django.db.models import Q
from rest_framework.pagination import PageNumberPagination

@api_view(["GET"])
def post_list_api(request):

    posts = Post.objects.all()

    search = request.GET.get("search")

    if search:
        posts = posts.filter(
            Q(title__icontains=search) |
            Q(content__icontains=search)
        )
    author = request.GET.get("author")

    if author:
        posts = posts.filter(
        user_id=author
    )    
    paginator = PageNumberPagination()
    paginator.page_size = 3

    result_page = paginator.paginate_queryset(
        posts,
        request
    )

    serializer = PostSerializer(
        result_page,
        many=True
    )

    return paginator.get_paginated_response(serializer.data)

@api_view(["GET"])
def post_detail_api(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    serializer = PostSerializer(post)

    return Response(serializer.data)

@api_view(["POST"])
@authentication_classes([CookieJWTAuthentication])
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
@authentication_classes([CookieJWTAuthentication])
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

@api_view(['POST'])
@authentication_classes([CookieJWTAuthentication])
@permission_classes([IsAuthenticated])
def like_post(request, post_id):

    print("VIEW USER:", request.user)
    print("IS AUTH:", request.user.is_authenticated)

    post = get_object_or_404(
        Post,
        id=post_id
    )

    like = Like.objects.filter(
        post=post,
        user=request.user
    )

    if like.exists():
        like.delete()
        liked = False
    else:
        Like.objects.create(
            post=post,
            user=request.user
        )
        liked = True

    return Response({
        "liked": liked,
        "likes_count": post.likes.count()
    })

@api_view(["GET"])
def comment_list(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    comments = post.comments.all()

    serializer = CommentSerializer(
        comments,
        many=True
    )

    return Response(serializer.data)