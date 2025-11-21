
from django.contrib import admin
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Home,name='home'),
    #path('teachers/',include('teachers.urls'))
    path('',include('teachers.urls')),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns
static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

