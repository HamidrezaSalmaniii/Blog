from django.contrib import admin
from .models import Author,Post,Tag,Comment
# Register your models here.
class PostAdmin (admin.ModelAdmin):
    list_filter = ("author" , "date" , "tags")
    list_display = ("title" , "date" , "author")
    prepopulated_fields = {"slug": ("title",)}
    
class Commnets(admin.ModelAdmin):
    list_display = ("user_name" , "post","date")
    

admin.site.register(Author)
admin.site.register(Tag)
admin.site.register(Post ,PostAdmin)
admin.site.register(Comment,Commnets)
