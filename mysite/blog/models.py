from django.db import models
from django.db.models import CharField
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse

# Create your models here.

class Tag(models.Model):
    caption= CharField()

    def __str__(self):
        return self.caption


class Post(models.Model):
    slug= models.SlugField( unique=True, db_index=True)
    source= models.CharField(blank=True)
    date= models.DateField(auto_now=True)
    img_name= models.CharField(blank=True)
    title_page=models.CharField(null=False)
   # excerpt= models.TextField(blank=True)
    context= models.TextField(default=" ", blank=True)
    tags=models.ManyToManyField(Tag)

    #def save(self, *args, **kwargs):
      #  self.slug = slugify(self.title_page)
      #  super().save(*args, **kwargs)

    def get_absolute_url(self): # we can see obj from this model with this url
        return reverse("post_detail", args=[self.slug])

    def __str__(self):
        return self.title_page


class Comments(models.Model):
    post=models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    user_name=models.CharField(max_length=10)
    comment = models.TextField()
    rating=models.IntegerField( validators=[ MinValueValidator(1),MaxValueValidator(5)] )

    def __str__(self):
        return self.comment

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='profiles/')
    theme_preference = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class Favorite(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    post= models.ForeignKey(Post, on_delete=models.CASCADE)



