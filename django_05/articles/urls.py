from django.urls import path
from . import views

app_name = 'articles'

urlpatterns = [
    # index 페이지와 URL 매핑
    path('', views.index, name='index'),
    # 게시글 상세보기 URL 매핑 : Variable Routing
    path('<int:article_pk>/', views.detail, name='detail'),
    # 게시글 생성 URL 매핑 
    path('create/', views.create, name='create'),
    # 게시글 업데이트 URL 매핑
    path('<int:article_pk>/update/', views.update, name='update'),
    # 게시글 삭제 URL 매핑
    path('<int:article_pk>/delete/', views.delete, name='delete'),
]