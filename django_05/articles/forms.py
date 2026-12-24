from django import forms

from .models import Article

# 1. Django Form
class ArticleForm(forms.Form):
    title = forms.CharField(max_length=10, label='제목')
    content = forms.CharField(widget=forms.Textarea, label='내용')

# 2. Django ModelForm
class ArticleModelForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ('title', 'content',)

        labels = {
            'title': '제목',
            'content': '내용'
        }
    