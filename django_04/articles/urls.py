from django.urls import path
from . import views

app_name = 'articles' # Namespace 

urlpatterns = [
    # name = Naming URL Pattern
    path('', views.index, name='index'),
    # Variable Routing을 통해 요청 URL에 포함된 특정 값을 변수로 추출하여 View 함수의 인자로 전달
    # 현재 Variable Routing을 통해 변수로 추출한 값은 View의 'detail'이라는 함수의 매개변수로서 사용한다,
    path('<int:article_pk>/', views.detail, name='detail'),
    # 새로운 데이터를 입력받을 페이지 렌더링을 위한 경로
    path('new/', views.new, name='new'),
    # 입력받은 데이터를 실제 DB에 생성을 하기 위한 View 함수 연결 경로
    path('create/', views.create, name='create'),
    # 사용자가 데이터를 새로 생성할 때 POST 메서드를 활용한 form 레더링 경로
    path('post/', views.post, name = 'post'),
    # 사용자가 데이터를 새로 생성할 때 POST 요청에 대한 처리를 하기위한 View 함수
    path('postcreate/', views.postCreate, name='postCreate'),
    # 게시글 삭제를 위한 URL 매핑
    path('<int:article_pk>/delete', views.delete, name='delete'),
    # 게시글 수정을 위한 페이지 렌더링을 위한 URL 매핑
    path('<int:article_pk>/edit/', views.edit, name='edit'),
    # 게시글 수정 페이지를 통해 호출되는 URL 매핑
    path('<int:article_pk>/update/', views.update, name='update'),
]