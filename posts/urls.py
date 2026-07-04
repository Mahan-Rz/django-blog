from django.urls import path, reverse_lazy
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='create_post'),
    path('<int:post_id>/', views.post_detail, name='post_detail'),
    path('<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('login/', views.Login.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(next_page=reverse_lazy('post_list')), name='logout'),
    path('signup/', views.Signup.as_view(), name='signup'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('dashboard/', views.dashboard, name='dashboard'),
]