from django import forms
from .models import Article

# Article Model Form 클래스
class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = '__all__'

        labels = {
            'title': '제목',
            'content': '내용',
            'image': '사진',
        }
