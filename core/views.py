from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Testimonial, GalleryImage, ContactMessage
from services.models import Service
from products.models import Cow
from blog.models import Post


def home(request):
    testimonials = Testimonial.objects.filter(is_featured=True)[:6]
    services = Service.objects.filter(is_active=True)[:4]
    featured_cows = Cow.objects.filter(is_available=True, is_featured=True)[:4]
    recent_posts = Post.objects.filter(is_published=True)[:3]
    gallery = GalleryImage.objects.all()[:8]
    context = {
        'testimonials': testimonials,
        'services': services,
        'featured_cows': featured_cows,
        'recent_posts': recent_posts,
        'gallery': gallery,
    }
    return render(request, 'core/home.html', context)


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone')
        message_text = request.POST.get('message')
        ContactMessage.objects.create(
            name=name, email=email, phone=phone, message=message_text
        )
        messages.success(request, 'Message sent! We will get back to you shortly.')
        return redirect('contact')
    return render(request, 'core/contact.html')


def gallery(request):
    images = GalleryImage.objects.all()
    return render(request, 'core/gallery.html', {'images': images})
