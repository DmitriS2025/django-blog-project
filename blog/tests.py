from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post, Comment

class SimpleTests(TestCase):
    def test_post_model(self):
        user = User.objects.create_user('testuser', 'test@test.com', 'testpass')
        post = Post.objects.create(title='Test', content='Test content', author=user)
        self.assertEqual(str(post), 'Test')
    
    def test_comment_model(self):
        user = User.objects.create_user('testuser', 'test@test.com', 'testpass')
        post = Post.objects.create(title='Test', content='Test content', author=user)
        comment = Comment.objects.create(post=post, author=user, content='Test comment')
        self.assertIn('testuser', str(comment))
