from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('services/', include('services.urls')),
    path('products/', include('products.urls')),
    path('bookings/', include('bookings.urls')),
    path('blog/', include('blog.urls')),
    # Internal dashboard
    path('dashboard/', include('farm_operations.urls')),
    path('livestock/', include('livestock.urls')),
    path('workers/', include('workers.urls')),
    path('expenses/', include('expenses.urls')),
    path('inventory/', include('inventory.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Customize admin
admin.site.site_header = "Young Don Farm Admin"
admin.site.site_title = "YDF Admin"
admin.site.index_title = "Farm Management"
