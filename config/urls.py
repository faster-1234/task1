from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/users/', include('users.urls')),

    path('api/workspaces/', include('workspaces.urls')),

    path('api/tasks/', include('tasks.urls')),

    path('api/activities/', include('activities.urls')),
]