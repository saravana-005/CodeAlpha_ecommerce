from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('home/',views.home, name='home'),
    path('home/like/<int:post_id>/',views.like_post,name='like'),
    path('home/comment/<int:post_id>/',views.add_comment,name='comment'),
    path('',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('create/',views.create_post,name='create'),
    path('story/add/',views.add_story,name='add_story'),
    path('story/<int:story_id>/', views.view_story, name='view_story'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)