from urllib import response

from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post, Like

class PostModelTest(TestCase):
    def test_create_post(self):
        user = User.objects.create_user( username= "Mahan", password= "1234")

        post = Post.objects.create( user = user, title = "Test Post", content = "Hello")

        self.assertEqual(Post.objects.count(),1)
      
class LikeModelTest(TestCase):
    def test_create_like(self):

        user = User.objects.create_user(username= "mahan", password= "1234")

        post = Post.objects.create(user = user, title = "Test Post", content = "Hello")

        like = Like.objects.create(user = user, post = post)

        self.assertEqual(Like.objects.count(),1)
        self.assertEqual(Like.user, user)
        self.assertEqual(Like.post, post)

class LikePostTest(TestCase):

    def test_like_post(self):

        user = User.objects.create_user(username="mahan",password="1234")

        post = Post.objects.create(user=user,title="Test Post",content="Hello")

        self.client.force_login(user)

        response = self.client.post(f'/api/posts/{post.id}/like/')

        self.assertEqual(response.data["liked"], True)
        self.assertEqual(response.data["likes_count"], 1)
        self.assertEqual(Like.objects.count(), 1)

        response = self.client.post(f'/api/posts/{post.id}/like/')

        self.assertEqual(response.data["liked"], False)
        self.assertEqual(response.data["likes_count"], 0)
        self.assertEqual(Like.objects.count(), 0)
