from django.urls import path
from . import views

app_name = 'articles'

urlpatterns = [
    # index 페이지와 URL 매핑
    path('', views.index, name='index'),
    # 특정 id의 게시글을 상세보기 URL 매핑
    path('<int:article_id>/', views.detail, name='detail'),
    # 새로운 게시글 작성 페이지 URL 매핑 (DB 데이터 저장 X, 단순 생성 페이지)
    path('new/', views.new, name='new'),
    # 실제 데이터를 DB에 생성하는 로직 URL 매핑
    path('create/', views.create, name='create'),
    # 기존 게시글 수정 페이지 URL 매핑 (DB 데이터 수정 X, 단순 수정 페이지)
    path('<int:article_id>/edit/', views.edit, name='edit'),
    # 기존 게시글을 수정하여 DB에 업데이트하는 로직 URL 매핑
    path('<int:article_id>/update/', views.update, name='update'),
    # 게시글 삭제 로직 URL 매핑
    path('<int:article_id>/delete/', views.delete, name='delete')

]