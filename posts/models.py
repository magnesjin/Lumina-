from django.conf import settings
from django.db import models


def upload_to(instance, filename):
    """Generate upload path for blog post images."""
    return f'blog_images/{instance.author.id}/{filename}'


class BlogPost(models.Model):
    """Simple blog entry tied to the authenticated author."""

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blog_posts',
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to=upload_to, blank=True, null=True, help_text='Upload an image for your blog post')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.title} by {self.author}'
