from django.db import models
class Blog(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    def __str__(self):
        return self.title
class Comment(models.Model):
    blog = models.ForeignKey(Blog, related_name='comments',on_delete=models.CASCADE)
    text = models.TextField()
    def __str__(self):
        return f"Comment on {self.blog.title}"