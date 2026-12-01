from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from workshops import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),

    path('workshops/', views.workshop_list, name='workshop_list'),
    path('add-workshop/', views.add_workshop, name='add_workshop'),
    path('edit-workshop/<int:pk>/', views.edit_workshop, name='edit_workshop'),
    path('delete-workshop/<int:pk>/', views.delete_workshop, name='delete_workshop'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)