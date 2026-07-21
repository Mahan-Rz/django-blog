from django.urls import path, reverse_lazy
from . import views
from .api_views import post_list_api , post_detail_api, create_post_api, create_comment_api, like_post, comment_list

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='create_post'),
    path('<int:post_id>/', views.post_detail, name='post_detail'),
    path('<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("api/posts/", post_list_api, name="api_posts"),
    path("api/posts/<int:post_id>/", post_detail_api, name="api_post_detail"),
    path("api/posts/create/", create_post_api, name="api_create_post"),
    path("api/posts/<int:post_id>/comment/", create_comment_api, name="api_create_comment"),
    path('api/posts/<int:post_id>/like/', like_post, name='api_like_post'),
    path('api/posts/<int:post_id>/comments', comment_list, name="api_comment_list")
]