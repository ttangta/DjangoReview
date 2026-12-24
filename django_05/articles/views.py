from django.shortcuts import render, get_object_or_404, redirect

# articles 앱의 Model 클래스 임포트
from . models import Article

# Django Cache 사용
from django.core.cache import cache

# Django Form 임포트
from .forms import ArticleForm, ArticleModelForm

# Create your views here.

# 메인페이지 Template 렌더링 view 함수
def index(request):
    # Cache에 저장된 articles 가져오기
    articles = cache.get('articles_list')

    # 만약 Cache Miss 발생 시 QuerySet API를 통해 DB의 articles_article 테이블에 존재하는 모든 데이터 조회 후 Cache 등록
    if articles is None:
        articles = list(Article.objects.all()) # QuerySet을 즉시 평가해서 조회 결과를 리스트로 변환

        cache.set('articles_list', articles, timeout=60) # 조회 결과를 캐쉬에 60초 동안 저장

    # Template에서 사용할 데이터를 전달하기 위한 Dict 객체 생성
    context = {
        'articles': articles
    }

    return render(request, 'articles/index.html', context)

# 게시글 상세 보기
def detail(request, article_pk):
    # cache에서 데이터를 조회하는 것은 가능하지만 현재는 get_object_or_404 를 통해 pk 값을 통해 직접 데이터를 찾는 것이 효율적
    # # 'articles_list' 키로 캐시에 저장된 전체 게시글 리스트 조회 (Cache Miss 시 None 반환)
    # articles = cache.get('articles_list') #

    # article = None

    # # 목록 캐시가 있으면 article_pk가 일치하는 게시글 찾기
    # if articles is not None:
    #     for cached_article in articles:
    #         if cached_article.pk == article_pk:
    #             article = cached_article
    #             break

    # # 캐시가 없거나 해당 게시글을 찾지 못하면 DB에서 조회
    # if article is None:
    #     article = get_object_or_404(Article, pk=article_pk)

    article = get_object_or_404(Article, pk=article_pk)

    context = {
        'article': article,
    }

    return render(request, 'articles/detail.html', context)

# 게시글 생성 (request.method를 통해 GET/POST 요청 별 분기 처리)
# Django Form 객체 사용 연습
def create(request):
    # POST 요청인 경우
    if request.method == 'POST':
        form = ArticleForm(request.POST) # Bound Form

        if form.is_valid():
            # title = form.cleaned_data['title'] KeyError 발생하기 때문에 .get() 사용
            title = form.cleaned_data.get('title')
            content = form.cleaned_data.get('content')
            article = Article(title=title, content=content) # Model Instance 객체 생성
            article.save() # DB articles_article 테이블에 데이터 저장

            # DB에 새로운 데이터 생성 됨으로 Cache와의 불일치 발생
            # Cache 무효화 진행
            cache.delete('articles_list')

            return redirect('articles:detail', article.pk) # 생성된 Model Instance 객체의 pk값을 전달하면 detail GET 재요청 발생
    else:
        form = ArticleForm() # Unbound Form

    return render(request, 'articles/create.html', {'form': form}) # GET 요청이면 폼 Unboud Form 객체를, 만약 is_valid()가 False인 경우에는 errors를 포함한 Form 전달 하여 Template

# 게시글 수정 (request.method를 통해 GET/POST 요청 별 분기 처리)
def update(request, article_pk):
    article = Article.objects.get(pk=article_pk)
    # POST 요청인 경우
    if request.method == 'POST':
        form = ArticleModelForm(request.POST, instance=article) # 수정 후 제목과 내용은 request.POST에서 가져오고, 수정된 제목과 내용을 저장할 기존 게시글을 수정 대상 instance=article
        if form.is_valid():
            form.save()
            return redirect('articles:detail', article.pk)
    # GET 요청인 경우
    else:
        form = ArticleModelForm(instance=article)

    context = {
        'article': article,
        'form': form,
    }

    return render(request, 'articles/update.html', context)

# 게시글 삭제
def delete(request, article_pk):
    # 삭제할 게시글 Model Instacne로 조회
    article = Article.objects.get(pk=article_pk)

    # 해당 Model Instance를 DB에서 삭제
    article.delete()

    # Model Instance 삭제로 인한 Cache와 DB 데이터 불일치 발생 : Cache 무효화 진행
    cache.delete('articles_list')

    # 삭제 또한 POST 요청이므로 redirect를 통해 전체 게시글 조회 페이지로 이동
    return redirect('articles:index')
