from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/auth/", include("apps.authentication.urls")),
    path("api/sermons/", include("apps.sermons.urls")),
    path("api/events/", include("apps.events.urls")),
    path("api/blog/", include("apps.blog.urls")),
    path("api/donations/", include("apps.donations.urls")),
    path("api/contact/", include("apps.contact.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
