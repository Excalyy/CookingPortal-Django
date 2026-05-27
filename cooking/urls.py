from django.urls import path, re_path
from django.views.generic import TemplateView
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from .views import *

from rest_framework_simplejwt.views import (
    TokenVerifyView, 
    TokenObtainPairView, 
    TokenRefreshView
)


schema_view = get_schema_view(
   openapi.Info(
      title="Snippets API",
      default_version='v1',
      description="Документация по API к ресурсу кулинария",
      terms_of_service="https://www.google.com/policies/terms/",
      contact=openapi.Contact(email="exxy@snippets.local"),
      license=openapi.License(name="BSD License"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path('', Index.as_view(), name='index'),
    path('category/<int:pk>/', ArticleByCategory.as_view(), name='category_list'),
    path('post/<int:pk>/', PostDetail.as_view(), name='post_detail'),
    path('add_post/', AddPost.as_view(), name='add'),
    path('post/<int:pk>/update/', PostUpdate.as_view(), name='update'), 
    path('post/<int:pk>/delete/', PostDelete.as_view(), name='delete'),
    path('search/', SearchResult.as_view(), name='search'),
    path('password/', UserPasswordChange.as_view(), name='password_change'),
    path('add_comment/<int:post_id>', add_comment, name='add_comment'), 
    path('login/', user_login, name='login'),
    path('profile/<int:user_id>', profile, name='profile'), 
    path('logout/', user_logout, name='logout'),
    path('register/', user_registration, name='registration'),

    # API 
    path('posts/api/', CookingAPI.as_view(), name='CookingAPI'),
    path('posts/api/<int:pk>', CookingAPIDetail.as_view(), name='CookingAPIDetail'),
    path('category/api/', CookingAPICategory.as_view(), name='CookingAPICategory'),
    path('category/api/<int:pk>', CookingAPICategoryDetail.as_view(), name='CookingAPICategoryDetail'),
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),


    # Swagger
    path(
        "swagger-ui/",
        TemplateView.as_view(
            template_name="swagger/swagger_ui.html",
            extra_context={"schema_url": "openapi-schema"},
        ),
        name="swagger-ui",
    ),

    re_path(r'^swagger(?P<format>\.json|\.yaml)$' , schema_view.without_ui(cache_timeout=1), name='schema-json'),
]