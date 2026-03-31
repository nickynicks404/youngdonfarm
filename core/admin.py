from django.contrib import admin
from .models import Testimonial, GalleryImage, ContactMessage

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'rating', 'is_featured', 'created_at']
    list_editable = ['is_featured']

@admin.register(GalleryImage)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_at']

@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'created_at', 'is_read']
    list_editable = ['is_read']
