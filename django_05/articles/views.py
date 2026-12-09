from django.shortcuts import render, get_object_or_404, redirect

# articles 앱의 Model 클래스 임포트
from . models import Article

# Django Cache 사용
from django.core.cache import cache

# Django Form 사용을 위한 article 앱의 Form 클래스 임포트
from .forms import ArticleForm

# Create your views here.

# 메인페이지 Template 렌더링 view 함수
def index(request):

    # Cache에 저장된 articles 가져오기
    articles = cache.get('articles_list')

    # 만약 Cache Miss 발생 시
    if articles is None:
        # 전체 게시글 조회 및 list()를 통한 QuerySet 즉시 평가
        articles = list(Article.objects.all())

        # 조회 결과를 Cache에 60초 동안 저장
        cache.set('articles_list', articles, timeout=60)

    # Template에서 사용할 데이터를 전달하기 위해 딕셔너리 형태의 context 객체 생성
    context = {
        'articles': articles
    }

    return render(request, 'articles/index.html', context)

# 특정 게시글 상세 조회를 위한 Template 렌더링 view 함수
def detail(request, article_id):
    # Variable Routing을 통해 전달받은 'article_pk'를 활용하여 DB articles_article 테이블에 pk값이 일치하는 값 가져오기
    # 존재하지 않는다면 404 에러 발생
    article = get_object_or_404(Article, pk=article_id)

    # context 객체에 조회된 article 데이터 담기
    context = {
        'article': article
    }

    # Template 렌더링 HTTP Response 생성
    return render(request, 'articles/details.html', context)

# 새로운 게시글 작성 Template 렌더링 view 함수
def new(request):
    form = ArticleForm()
    context = {
        'form': form,
    }
    # return render(request, 'articles/new.html')

    # Article Form Class Template 전달
    return render(request, 'articles/form_new.html', context)

# 새로운 게시글을 DB에 반영하기 위한 view 함수
def create(request):
    # Django Form을 통한 게시글 생성 로직
    # Bound Form 객체 생성
    form = ArticleForm(request.POST)

    # form 객체 유효성 검증
    if form.is_valid():
        # 정제된 데이터 추출
        title = form.cleaned_data['title']
        content = form.cleaned_data['content']

        # 정제된 데이터를 통해 Article Model Class Instance 생성 & DB에 저장
        article = Article(title=title, content=content)
        article.save()

        return redirect('articles:detail', article.id)
    else: 
        # 유효성 검증에 실패한 경우
        # 오류 정보와 기존 입력값이 포함된 Bound Form 전달
        context = {
            'form': form
        }
        return render(request, 'articles/new.html', context)



    # # HTTP POST 요청의 Body에 포함된 폼 데이터 추출
    # title = request.POST.get('title')
    # content = request.POST.get('content')

    # # DB에 저장할 Model Instance 객체 생성 및 필드값 할당
    # article = Article(title=title, content=content)

    # # Model Instance의 save() 메서드를 호출하여 DB에 저장
    # article.save()

    # # DB에 새로운 게시글이 추가되어 기존 캐시 데이터와
    # # DB 데이터의 불일치가 발생하므로 Cache 무효화 진행
    # cache.delete('articles_list')    

    
    # # 저장된 article을 게시글 생성 후 detail에서 사용하기 위해 context 객체 생성
    # # 불필요한 코드 : 이유로는 redirect 시 article.id를 함께 보내고 detais view 함수 내부에서 article.id 값을 통해 데이터를 조회하기 때문
    # # context = {
    #     # 'article': article
    # # }
   
    # # PRG 패턴에 따라 클라이언트가 게시글 상세 페이지로 
    # # 새로운 GET 요청을 보내도록 리다이렉트 응답 반환
    # return redirect('articles:detail', article.id)

# 기존 게시글을 수정하기 위한 Template 렌더링 함수
def edit(request, article_id):
    # 수정하고자 하는 데이터 조회
    article = get_object_or_404(Article, pk=article_id)

    # 게시글 수정 Template에서 기존 데이터의 값을 기본적으로 표시하기 위해 article 객체 전달
    context = {
        'article': article
    }

    return render(request, 'articles/edit.html', context)

# 기존 게시글을 수정하여 DB에 수정 반영하는 view 함수
def update(request, article_id):
    # HTTP POST 요청의 Body에 포함된 폼 데이터 추출
    title = request.POST.get('title')
    content = request.POST.get('content')

    # DB에서 article_id 번째 데이터 조회
    # 게시글 상세 페이지에서 수정하기 때문에 article_pk에 대한 게시글이 존재하는 상황이라 가정하고 get() 메서드 사용
    article = Article.objects.get(pk=article_id)

    # 조회된 데이터의 필드값 재할당
    article.title = title
    article.content = content

    # DB에서 조회한 기존 Model Instace이므로
    # save() 메서드 호출 시 SQL UPDATE 쿼리 실행
    article.save()

    # DB 데이터 수정에 따라 기존 Cache 데이터와 불일치 발생
    # Cache 무효화 진행
    cache.delete('articles_list')

    # PRG 패턴에 따라 클라이언트가 게시글 상세 페이지로
    # 새로운 GET 요청을 보내도록 리다이렉트 응답 반환
    return redirect('articles:detail', article.id)

# 게시글 삭제를 view 함수
def delete(request, article_id):
    # Variable Routing을 통해 전달받은 article_id의 값과 일치하는 DB의 pk값의 데이터 조회
    article = Article.objects.get(pk=article_id)

    # DB에서 조회된 article 삭제
    article.delete()

    # article 삭제로 인한 기존 Cache와 DB 불일치 발생
    # cache 무효화 진행
    cache.delete('articles_list')

    # PRG 페턴에 따라 클라이언트가 데이터 삭제 후 
    # 메인 페이지로 이동하는 새로운 GET 요청을 보내도록 리다이렉트 응답 반환
    return redirect('articles:index')