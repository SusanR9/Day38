from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from blog.views import BlogPostViewSet, CommentViewSet # pyright: ignore[reportMissingImports]

router = DefaultRouter()
router.register('blog_posts', BlogPostViewSet)
router.register('comments', CommentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

from blog.views import home

urlpatterns = [
    path('', home),   # 👈 homepage
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
from blog.views import home
urlpatterns = [
    path('', home),   # 👈 homepage
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]