from django.shortcuts import render
# articles 앱 디렉터리 내부의 models 파일에서 Article 이라는 이름의 Model Class 포함시키기
from . models import Article

# Create your views here.
def index(request):
    # View 함수에서 QuerySet API를 통해 DB의 articles_article에 데이터 모두 조회
    articles = Article.objects.all()

    # Template에서 사용할 데이터를 전달하기 위해 딕셔너리 형태의 content 객체 생성 및 render 시 Template 전달
    context = {
        'articles': articles
    }

    return render(request, 'articles/index.html', context)

def detail(request):
    pass