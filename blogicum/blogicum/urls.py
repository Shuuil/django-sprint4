from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth.views import LoginView, LogoutView
from users.views import RegistrationView

urlpatterns = [
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('auth/registration/', RegistrationView.as_view(), name='registration'),
    path('auth/registration/', RegistrationView.as_view(), name='registration'),
    path('admin/', admin.site.urls),
    path('pages/', include('pages.urls', namespace='pages')),
    path('auth/', include('django.contrib.auth.urls')),
    path('', include('blog.urls', namespace='blog')),
    path('', include('users.urls', namespace='users')),
]

handler404 = 'pages.views.page_not_found'
handler500 = 'pages.views.server_error'

if not settings.DEBUG:
    from django.views.static import serve
    urlpatterns += [path('media/<path:path>', serve, {'document_root': settings.MEDIA_ROOT})]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

CSRF_FAILURE_VIEW = 'pages.views.csrf_failure'
