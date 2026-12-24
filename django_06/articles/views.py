from django.shortcuts import render, redirect, get_object_or_404

from .models import Article

from django.core.cache import cache

from .forms import ArticleForm

# Create your views here.
def index(request):

    articles = cache.get('articles_list')

    if articles is None:
        articles = list(Article.objects.all())

        cache.set('articles_list', articles, timeout=60)

    context = {
        'articles': articles
    }

    return render(request, 'articles/index.html', context)

def create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)

        if form.is_valid():
            article = form.save()

            # DB에 새로운 데이터 생성으로 기존 cache와 다른 상태를 가지게 되므로 기존 cache 무효화 진행
            cache.delete('articles_list')

            return redirect('articles:index') # 추후 detail 페이지로 이동하게 변경

    else:
        form = ArticleForm()

    # HTTP Request Method 가 GET 이거나, ArticleForm 객체 저장 시 유효성 검증을 실패한 경우
    context = {
        'form': form
    }
    return render(request, 'articles/create.html',context)

def detail(request, article_pk):
    article = get_object_or_404(Article, pk=article_pk)

    context = {
        'article': article
    }

    return render(request, 'articles/detail.html', context)

def update(request, article_pk):
    article = get_object_or_404(Article, pk=article_pk)

    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)

        if form.is_valid():
            form.save()

            cache.delete('articles_list')

            return redirect("articles:detail", article_pk)

    else:
        form = ArticleForm(instance=article)

    context = {
        'article': article,
        'form': form
    }

    return render(request, 'articles/update.html', context)

def delete(request, article_pk):
    article = get_object_or_404(Article, pk=article_pk)

    article.delete()

    cache.delete('articles_list')

    return redirect('articles:index')