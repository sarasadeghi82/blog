from django.contrib import admin
from .models import Post, Tag , Profile
# Register your models here.


class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title_page", )}


admin.site.register(Post, PostAdmin)
admin.site.register(Tag)



admin.site.register(Profile)
