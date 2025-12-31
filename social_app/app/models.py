from django.db import models
from django.contrib.auth.models import User
from .validators import validate_story
from django.utils import timezone
from datetime import timedelta

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    followers = models.ManyToManyField(
        User, related_name='following', blank=True
    )

    def __str__(self):
        return self.user.username
    
class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    media = models.FileField(
        upload_to='post/media/',
        blank=True,
        null=True,
        validators=[validate_story]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.id}"
    
    def is_video(self):
        return self.media and self.media.name.lower().endswith(('.mp4','.webm','.ogg'))


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Story(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    media = models.FileField(upload_to='stories/',validators=[validate_story])
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return timezone.now() > self.created_at + timedelta(hours=24)
    
    def is_video(self):
        return self.media and self.media.name.lower().endswith(('.mp4','.webm','.ogg'))

    
class Like(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='like')

    class Meta:
        unique_together = ('user','post')