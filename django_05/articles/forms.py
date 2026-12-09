# Django Form 클래스를 관리하는 파일

from django import forms

# 게시글 입력 데이터를 관리하기 위한 Form 클랴스
class ArticleForm(forms.Form):
    title = forms.CharField(max_length=10, label='제목', required=True)
    content = forms.CharField(widget=forms.Textarea, label='내용', required=True)
