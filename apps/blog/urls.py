from django.urls import path
from .import views

app_name='blog'

urlpatterns = [
    path('',views.blog_list,name='blog_list'),
    path('download/<int:blog_id>',views.download_blog_pdf,name='download_blog_pdf'),
    path('detail/<int:blog_id>',views.blog_detail,name='blog_detail')

    
]
