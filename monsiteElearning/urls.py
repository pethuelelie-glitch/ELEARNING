from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('mentor/', include('mentor.urls')),
    path('student/', include('student.urls')),
    path('instructeur/', include('instructeur.urls')),
    path('forums/', include('forums.urls')),
    path('chat/', include('chat.urls')),
    path('parcours/', include('parcours.urls')),
    path('', include('website.urls')),

]
