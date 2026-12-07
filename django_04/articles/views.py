from django.shortcuts import render, get_object_or_404, redirect
# articles 앱 디렉터리 내부의 models 파일에서 Article 이라는 이름의 Model Class 포함시키기
from . models import Article

# Django Cache 사용 실습
from django.core.cache import cache

# Create your views here.
def index(request):
    # View 함수에서 QuerySet API를 통해 DB의 articles_article에 데이터 모두 조회
    # articles = Article.objects.all()

    # Cache 사용 실습 에시
    articles = cache.get('articles_list')

    # Cache Miss가 발생한 경우
    if articles is None:
        # Database에 접근하여 전체 게시글 조회
        # list() 타입으로 사용하는 이유는 Django의 QuerySet이 지연 평가(Lazy Evaluation)라는 특징을 가지기 때문
        # list()를 통해 QuerySet을 즉시 평가하여 실제 조회 결과를 리스트 형태로 Cache에 저장
        articles = list(Article.objects.all())

        # 조회 결과를 Cache에 60초 동안 저장
        cache.set('articles_list', articles, timeout=60)

    # Template에서 사용할 데이터를 전달하기 위해 딕셔너리 형태의 context 객체 생성 및 render 시 Template 전달
    context = {
        'articles': articles
    }

    return render(request, 'articles/index.html', context)

# URL Routing 과정에서 URL에 포함된 변수 'article_pk'를 'details' 함수의 매개변수로 사용
def detail(request, article_pk):
    # View 함수에서 QuerySet API를 통해 DB의 articles_article 테이블의 pk값이 매개변수 article_pk 값과 일치한 데이터 한 행 (Model Instance) 가져옴
    # 현재는 View에서 QuerySet API 학습을 위해 get() 메서드 사용
    article = Article.objects.get(pk=article_pk) 

    # 하지만 get() 메서드의 특징으로 '조회 조건에 일치하는 데이터가 존재하지 않는 경우' DoseNotExist 에러 발생 
    # 이를 해결하기 위한 'get_object_or_404()' 메서드를 사용 -> 테이블에 해당 조건에 대한 데이터 없을 경우 404 Not Found 반환
    # article = get_object_or_404(Article, pk=article_pk)


    # Template에서 사용할 데이터를 전달하기 위해 딕셔너리 형테의 context 객체 생성 및 render 시 Template 전달
    context = {
        'article': article
    }

    return render(request, 'articles/detail.html', context)

# 게시글 생성을 위해 클라이언트에게 데이터를 입력받을 페이지를 렌더링하기 위한 View 함수
def new(request):
    return render(request, 'articles/new.html')

# 입력받은 데이터를 실제 DB에 저장하는 QuerySet API를 수행할 View 함수
def create(request):
    # new.html 템플릿에서 사용자에게 입력받은 데이터를 가지고 DB에 새로운 데이터 저장

    # 클라이언트가 Query String을 통해 전달한 데이터 중
    # 'title'이라는 Key에 해당하는 Value를 가져와 title 변수에 할당
    title = request.GET.get('title') 

    # 클라이언트가 Query String을 통해 전달한 데이터 중
    # 'content'이라는 Key에 해당하는 Value를 가져와 content 변수에 할당
    content = request.GET.get('content')

    print(f"title : {title}")
    print(f"content : {content}")

    # Model Instance 생성 
    # 1. 모델 인스턴스 생성과 필드값 할당 분리
    '''
    article = Article()
    article.title = title
    article.content = content 
    '''
    # 2. 모델 인스턴스 생성 시 필드값 할당
    article = Article(title=title, content=content)

    # save() 메서드 호출 전 Model Instance 필드 값 확인
    print('save() 이전 article 객체 필드값')
    print(article.pk) # save() 호출 전이기 때문에 PK값이 할당되어 있지 않음
    print(article.title) # 클라이언트의 요청에 데이터를 이용하여 필드값 할당
    print(article.content) # 클라이언트의 요청에 데이터를 이용하여 필드값 할당
    print(article.created_at)
    print(article.updated_at)


    print('*' * 50) 
    # QuerySet API를 통해 article 객체 DB articles_article 테이블에 저장
    article.save()

    print(article.pk)
    print(article.title)
    print(article.content)
    print(article.updated_at)
    print(article.updated_at)

    # Cache의 문제인 원본 데이터와 Cache에 저장된 데이터가 서로 일치하지 않을 수 있음 (데이터 생성 후 실제 Database와 Cache 데이터가 불일치)
    
    # 기존 Cache 무효화
    cache.delete('articles_list')

    context = {
        'article': article
    }

    #return render(request, 'articles/create.html', context)

    return redirect('articles:detail', article.pk)

# 게시글 생성을 위해 클라이언트에게 데이터를 입력받을 페이지를 렌더링하기 위한 View 함수 (해당 템플릿의 form의 메서드는 POST)
def post(request):
    return render(request, 'articles/post.html')

# POST 요청에 대한 데이터 생성을 위한 View 함수
def postCreate(request):
    # request.POST.get()을 통해 요청 본문으로 넘어온 데이터 추출
    title = request.POST.get('title')
    content = request.POST.get('content')

    print(title)
    print(content)

    # POST 요청을 통해 전달받은 데이터를 기반으로 Model Instance 생성
    article = Article(title=title, content=content)

    # save() 메서드를 통해 DB의 articles_article 테이블에 데이터 저장
    article.save()

    # 게시글 새로 생성 뒤 cache와 실제 Database의 불일치를 해결하기 위해 기존 cache 무효하
    cache.delete('articles_list')

    context = {
        'article':article
    }

    # return render(request, 'articles/create.html', context)
    return redirect('articles:detail', article.pk)

# 게시글 삭제를 위한 View 함수 
def delete(request, article_pk):
    # QuerySet API 
    # 1. Variable Routing을 통해 URL 경로에 포함된 article_pk 변수값을 통해 pk값이 article_pk인 데이터 조회
    article = Article.objects.get(pk=article_pk)
    # 2. delete() 메서드를 사용하여 해당 데이터 삭제
    article.delete()

    # 게시글이 삭제된 이후 기존 cache와 DB의 불이치를 해결하기 위해 cache 무효화
    cache.delete('articles_list')

    # 3. DB의 데이터 변경에 대한 요청이므로 redirect를 통해 요청에 대한 작업 처리 후 메인페이지로 이동
    return redirect('articles:index')

# 게시글 수정을 위한 Template 렌더링 View 함수
def edit(request, article_pk):
    # QuerySet API
    # 1. Variable Routing을 통해 URL 경로에 포함된 article_pk 변수값을 통해 pk값이 article_pk인 데이터 조회
    article = Article.objects.get(pk=article_pk)

    # 2. 조회된 Model Instance를 Template에서 사용할 수 있도록 객체 생성
    # 게시글 수정 시 기존에 저장된 데이터의 값을 기본값으로 사용하기 위해 article Model Instance 사용을 위한 context
    context = {
        'article': article
    }

    # 3. Template 렌더링
    return render(request, 'articles/edit.html', context)

# 수정된 게시글 내용을 DB에 반영하기 위한 View 함수
def update(request, article_pk):
    # QuerySet API
    # 1. Variable Routing을 통해 URL 경로에 포함된 article_pk 변수값을 통해 pk값이 article_pk인 데이터 조회
    article = Article.objects.get(pk=article_pk)

    # 2. HTTP POST 요청 본문의 데이터 가져오기
    title = request.POST.get('title')
    content = request.POST.get('content')

    print(f'기존 제목: {article.title} | 변경될 제목: {title}')
    print(f'기존 내용: {article.content} | 변경될 내용: {content}')

    # 3. 기존 Model Instance의 필드값을 요청 본문의 데이터로 변경
    article.title = title
    article.content = content

    # 4. save() 메서드 호출 : 해당 Model Instance는 id(pk) 값이 존재하므로 새로운 데이터 생성이 아닌, 데이터 수정 작업
    article.save()

    # 게시글 수정 후 기존 cache와 DB 불일치를 해결하기 위해 cache 무효화
    cache.delete('articles_list')

    # 5. 변경된 내용을 상세조회하기 위해 redirect
    return redirect('articles:detail', article.pk)