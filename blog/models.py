from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.
class Tag(models.Model):
    caption = models.CharField(max_length=50)
    def __str__(self):
        return f"{self.caption}"
    

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email_address = models.EmailField(max_length=254)
    def __str__(self):
        return f"{self.first_name}{self.last_name}"

class Post(models.Model):
    title = models.CharField(max_length=150)
    excerpt = models.CharField(max_length=200)
    image = models.ImageField(null=False,upload_to="posts")
    date = models.DateField(auto_now=True)
    slug = models.SlugField(unique=True,db_index=True)
    content = models.TextField(validators=[MinLengthValidator(10)])
    author = models.ForeignKey(Author,on_delete=models.SET_NULL,null=True,related_name="Posts")
    tags = models.ManyToManyField(Tag)
    def __str__(self):
        return f"{self.title}"
    
class Comment(models.Model):
    user_name = models.CharField(max_length=120,null=False)
    eamil_addres = models.EmailField()
    text = models.TextField(max_length=400 , null=False)
    post = models.ForeignKey(Post, on_delete=models.CASCADE,related_name="comments")
    date = models.DateTimeField(auto_now=True,)
    # def __str__(self):
    #     return f"{self.post}|{self.user_name}"
