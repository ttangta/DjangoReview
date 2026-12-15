## 1. 학습 내용 요약

![Django Form 학습내용 요약](./images/01_Django%20Form%20학습내용%20요약.png)

1. Django가 제공하는 **Form**을 통해 입력 데이터가 정확한지 확인.
2. 입력된 정보를 자동으로 **Model Form** 클래스의 **`save()`** 메서드를 통해 데이터베이스에 저장하고, 사용자에게 결과를 응답
3. 사용자가 잘못된 정보를 입력하면 Django의 Form 클래스가 제공하는 **`is_valid()`** 메서드를 통해 자동으로 오류 메시지를 전달

<br>
<hr>
<br>

## 2. Django Form

**Django Form**은 사용자로부터 데이터를 **입력받기 위한 입력 필드를 정의** (필드 직접 정의)하고, 전달받은 데이터의 유효성을 검증 및 정제하기 위한 클래스

Django의 `django.forms.Form` 클래스를 상속받아 사용하며, **Model Class와 독립적**으로 정의할 수 있다.

일반적인 HTML Form 태그만 사용하는 경우 개발자가 직접 수행해야 하는 데이터 처리 작업들을 Django Form을 통해 체계적을 수행 가능

![Form 개념도](./images/02_Django%20Form%20개념도.png)

<br>

### Django Form의 주요 역할

|기능|설명|
|---|---|
|입력 필드 정의|사용자로부터 입력받을 데이터의 종류 및 규칙 정의|
|HTML 생성|정의된 필드를 기반으로 HTML 입력 요소 생성|
|데이터 바인딩|클라이언트로부터 **전달받은 데이터를 Form 객체에 연결**|
|유효성 검증|입력 데이터가 정의된 규칙에 부합하는지 확인|
|데이터 정제|입력 데이터를 적절한 Python 자료형으로 변환 및 정제|
|에러 관리|유효성 검증 실패 시 에러 메시지 관련 및 출력|

<br>

### Django Form Class 정의

```python
# articles/forms.py

from django import forms

class ArticleForm(forms.Form):
  title = forms.CharField(
    label = '제목',
    max_length = 10,
    required = True # 기본값
  )

  content = forms.CharField(
    label = '내용',
    widget = forms.Textarea,
    required = True
  )
```

`forms.Form` 클래스를 상속받아 **`ArticleForm`** 이라는 **사용자 정의 Form Class** 생성

각 필드에는 입력받을 데이터의 종류와 유효성 검증에 필요한 규칙을 정의

<details>
  <summary><strong>필드에 적용가능한 속성 및 설명</strong></summary>

  | 속성 | 설명 |
  |---|---|
  |`CharField`|문자열 데이터를 처리하는 Form Field|
  |`label`|HTML에서 사용자에게 표시할 필드 이름|
  |`max_length`|입력 가능한 최대 문자열 길이|
  |`required`|필수 입력 여부, 기본값 True|
  |`widget`|입력 필드를 표현할 HTML 요소 지정|
</details>

<br>

### Form Field와 Widget

- **Field** : 어떤 데이터를 입력받고 어떤 규칙으로 검증할 것인가?
- **Widget** : 해당 데이터를 입력받기 위한 HTML 요소를 어떻게 표현할 것인가?

![Field vs Widget](./images/03_Field%20&%20Widget.png)

Widget을 변경한다고 해서 Field의 데이터 검증 방식 자체가 HTML 맞춰 자동으로 변경되는 것 아님

<br>

### Bound Form 과 Unbound Form

#### 1. Unbound Form

입력 데이터가 바인딩되지 않은 Form 객체

```python
def new(request):
  form = ArticleForm() # Unbound Form

  context = {
    'form': form
  }

  return render(request, 'articles/new.html', context)
```

주로 클라이언트에게 **최초 입력 페이지를 제공할 때 사용**

Unbound Form에도 `initial` 을 통해 초기 표시값을 설정할 수 있음. (Unbound Form이 반드시 비어 있는 입력 폼을 의미하는 것 아님)

<br>

#### 2. Bound Form

입력 데이터가 바인딩된 Form 객체

```python
def create(request):
  form = ArticleForm(request.POST) # Bound Form

  if form.is_valid():
    print(form.cleaned_data)
```

주로 클라이언트로부터 **전달받은 데이터의 유효성을 검증하기 위해 사용**

<details>
  <summary><strong>Unbound Form vs Bound Form</strong></summary>

  **데이터 존재 여부가 아닌, 데이터가 바인딩되어있는지 여부를 기준으로 구분**

  |구분|Unbound Form|Bound Form|
  |---|---|---|
  |생성 방법|`ArticleForm()`|`ArticleForm(request.POST)`|
  |데이터 바인딩|X|O|
  |주요 목적|입력 폼 제공|입력 데이터 검증|
  |`is_bound`|False|True|
  |`is_valid()`|False|검증 결과에 따라 결정|
</details>

<br>

### 데이터 유효성 검증 : `is_valid()`

`is_valid()`는 Bound Form 객체에 바인딩된 데이터가 **Form Class에 정의된 검증 규칙을 만족하는지 확인**하는 메서드

```python
form = ArticleForm(request.POST)

if form.is_valid(): # True : 모든 유효성 검증 통과
  print('유효성 검증 성공')
else: # False : 유효성 검증 실패 또는 Unbound Form
  print('유효성 검증 실패')
```

유효성 검증에 성공하면 `cleaned_data` 를 통해 정제된 데이터를 사용할 수 있음.

실패한 경우 `errors` 를 통해 에러 정보 확인 가능 

<br>

### 데이터 정제 : `cleaned_data`

Form의 유효성 검증 과정에서 **정제된 데이터를 저장하는 딕셔너리**

클라이언트로부터 HTTP Form을 통해 전달받은 데이터 = 일반적으로 문자열

Django Form은 **정의된 Field를 기반**으로 해당 **데이터를 적절한 Python 자료형으로 변환**하거나 **불필요한 공백을 제거하는 등**의 정제 작업 수행

```python
# 1. HTTP Form을 통해 전달 받은 데이터
  {
    'name': '  ttangta  ',
    'age' : '29',
    'birth' : '2000-01-01'
  }

# 2. form.cleaned_data
  {
    'name': 'ttangta',
    'age': 29,
    'birth': datetime.data(2000,1,1)
  }

# 3. 정제된 데이터 사용법
if form.is_valid():
  title = form.cleaned_data['title']
  content = form.cleaned_data['content']
```

<br>

### 에러 관리 : `errors`

유효성 검증 과정에서 발생한 에러 정보를 `errors` 속성을 통해 관리

```python
form = ArticleForm(request.POST)

if form.is_valid():
  print(form.cleaned_data)
else:
  print(form.errors)
```

**유효성 검증에 실패한 Form 객체를 Template에 전달**하면 사용자에게 **에러 메시지 표시 가능**

실패한 기존 Bound Form 객체가 가지고 있는 정보

- 기존 입력한 데이터
- 유효성 검증 과정에서 발생한 에러 메시지
- 각 입력 필드의 정보

검증에 실패한 경우 기존 Bound Form 객체를 `render()` 를 통해 Template에 전달하는 것이 일반적

<br>

### Django Form의 HTML 렌더링

```html
<!--템플릿 페이지-->
<form action = "{% url:'articles:create' %}" method="POST">
  [% csrf_token %]
  {{ form.as_p }}

  <input type="submit" value="작성">
</form>
```

Django Form이 HTML 입력 요소를 생성해 주지만, 다음 요소까지 자동으로 생성하는 것은 아님 : **직접 작성해야 함**

- HTML <code>&lt;form&gt;</code>
- `action`, `method` 속성
- CSRF Token
- Submit 버튼

<br>

### 사용자 정의 유효성 검증

개발자가 직접 검증 규칙 정의 가능

#### 특정 필드에 대한 검증 : `clean_<field_name>()`

```python
class ArticleForm(forms.Form):
  title = forms.CharField(max_length=10)
  content = forms.CharField(widget=forms.Textarea)

  def clean_title(self):
    title = self.cleaned_data['title']

    if '광고' in title:
      raise forms.ValidationError(
        '제목에 광고라는 단어를 사용할 수 없습니다.'
      )

    return title
```

#### 여러 필드에 대한 검증 : `clean()`

'비밀번호'와 '비밀번호 확인'처럼 여러 필드의 관계를 검증해야 하는 경우 사용

```python
class RegisterForm(forms.Form):
  password = forms.CharField(
    widget=forms.PasswordInput
  )

  password_confirm = forms.CharField(
    widget=forms.PasswordInput
  )

  def clean(self):
    cleaned_data = super().clean()

    password = cleand_data.get('password')
    password_confirm = cleaned_data.get(
      'password_confirm'
    ) 

    if password and password_confirm:
      if password != password_confirm:
        raise forms.ValidationError(
          '비밀번호가 일치하지 않습니다,'
        )

    return cleaned_data
```

[Form 객체 유효성 검증 과정](./images/04_Form%20객체%20유효성%20검증%20과정.png)

<br>

### Django Form을 활용하여 DB 작업 수행 방법

**Django Form은 Model Class와 독립적**이기 때문에 **DB에 데이터 조작을 하기 위해서는 해당 로직을 개발자가 직접 작성**해야 함

```python
# articles/models.py
from django.db import models

class Article(models.Form):
  title = models.CharField(max_length=10)
  content = models.TextField()
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
```

```python
# articles/forms.py
from django import forms

class ArticleForm(forms.Form):
  title = forms.CharField(max_length=10)
  content = forms.CharField(widget=forms.Textarea)
```

```python
# articles/views.py
from django.shortcuts import render, redirect
from .forms import ArticleForm
from .models import Article

def create(request):
  if request.method == 'POST':

    # Bound Form 객체 생성
    form = ArticleForm(request.POST)

    # 데이터 유효성 검증
    if form.is_valid():

      # 정재된 데이터 추출
      title = form.cleaned_data['title']
      content = form.cleaned_data['content']

      # Model Instance 생성
      article = Article(
        title = title,
        content = content
      )

      # DB에 데이터 저장
      article.save()

      return redirect(
        'articles:detail', article.pk
      )
  
  else:
    # UnBound Form 객체 생성
    form = ArticleForm()

  context = {
    'form': form
  }

  return render(request, 'articles/new.html', context)
```

<br>

### Django Form을 사용하는 경우

입력 데이터와 **특정 Model Class**의 필드가 **직접적으로 대응하지 않는 상황**에서 유용

<details>
  <summary><strong>예시 상황</strong></summary>

  |기능|사용이유|
  |---|---|
  |검색 기능|검색 조건을 DB에 저장할 필요가 없음|
  |필터링 기능|조회 조건의 유효성 검증이 목적|
  |로그인|사용자 입력을 기반으로 인증 수행|
  |계산기|입력 데이터를 기반으로 연산 수행|
  |이메일 전송|입력 데이터를 외부 서비스에 전달|
  |여러 Model을 처리하는 입력 폼|특정 Model 하나에 종속되지 않음|

  로그인 과정에서는 User Model을 활용하여 DB에 저장된 사용자 정보를 조회하고 인증을 수행

  하지만 **Model을 활용하는 것**과 **Model을 기반으로 Form Field를 구성하는 것은 서로 다른 개념**

  **로그인의 목적**은 클라이언트로부터 입력받은 데이터를 기반으로 새로운 User Instance를 생성하거나 기존 Instance를 수정하는 것이 아니라, **입력받은 인증 정보를 통해 기존 사용자를 검증**하는 것

  따라서 특정 Model을 기반으로 Form Field를 자동 구성하거나 ModelForm의 `save()` 메서드를 활용할 필요 없음 => Django Form 만으로 충분히 구현 가능

  즉, Django Form이 특정 Model에 종속되지 않는다는 것과 Model을 사용하지 않는다는 의미가 아니라, **Form의 구조를 특정 Model에 기반하여 정의하지 않아도 된다**는 의미

</details>

<br>
<hr>
<br>

## 3. Django ModelForm

**Django ModelForm**은  **Model Class를 기반으로 Form Filed를 자동으로 생성**하고, **데이터 유효성 검증 및 정제**뿐만 아니라 **Model Instance의 생성, 수정, 저장까지 지원**하는 클래스

`django.forms.ModelForm` 클래스를 상속받아 사용

일반적인 Django Form이 입력 데이터의 처리에 집중한다면, **Django ModelForm은 입력 데이터 처리와 Model을 통한 데이터 저장 작업을 연결하는 역할까지 수행**

![Django ModelForm 개념도](./images/05_Django%20ModelForm%20계념도.png)

<br>

### Django ModelForm의 주요 역할

|기능|설명|
|---|---|
|입력 필드 자동 생성|Model Field를 기반으로 Form Field 생성|
|HTML 생성|Form Field를 기반으로 HTML 입력 요소 생성|
|데이터 바인딩|클라이언트 입력 데이터를 Form 객체에 연결|
|데이터 유효성 검증|Form 및 관련 Model의 유효성 검증|
|데이터 정제|입력 데이터를 적절한 Python 자료형으로 변환|
|에러 관리|검증 실패 시 에러 메시지 관리|
|Model Instance 처리|정제된 데이터를 기반으로 Model Instance 구성|
|DB 저장|`save()` 를 통해 데이터 생성 및 수정|

<br>

### Django ModelForm Class 정의

```python
# articles/models.py
from django.db import models

class Article(models.Model):
  title = models.CharField(max_length=10)
  content = models.Textarea()
  created_at = models.DateTimeField(auto_add_now=True)
  updated_at = models.DateTimeField(auto_add=True)
```

```python
# articles/forms.py
from django import forms
from .models import Article

class ArticleModelForm(forms.ModelForm):

  class Meta:
    model = Article
    fields = ['title', 'content']
```

Django ModelForm이 **`Article` Model Class를 참조**하여 **필요한 Form Field와 관련 속성을 생성**

<br>

### ModelForm의 내부 클래스 : `Meta`

ModelForm의 **`Meta` 내부 클래스**는 **어떤 Model Class를 기반**으로 Form을 생성하고, **어떤 필드를 사용할 것**인지 등의 **설정** 정의

#### 1. `model`

ModelForm이 참조할 Model Class 지정

```python
class Meta:
  model = Article # Article Model Class를 참조하겠다
```

<br>

#### 2. `fields`

Model Class의 필드 중 Form에 포함할 필드를 지정

```python
class Meta:
    model = Article
    fields = ['title', 'content'] # 지정한 Model Class의 필드 중 ModelForm에서 사용할 필드 지정

    # Model Class의 모든 필드를 사용하고자 하는 경우
    # fields = '__all__'
```

`__all__` 이라고 해서 **모든 Model Field가 무조건 Form Field로 생성되는 것이 아님**

|Model Field|제외 이유|
|---|---|
|자동 생성 PK|사용자 입력 대상이 아닌 자동 생성 필드|
|`auto_now_add=True`|생성 시 Django가 자동으로 관리|
|`auto_now=True`|저장 시 Django가 자동으로 관리|
|`editable=False`|사용자 입력 및 수정 대상이 아님|

실제 프로젝트에서는 `__all__` 보다 입력을 허용할 필드를 명시적으로 지정하는 것이 안전

- 추후 Model Class에 권한이나 관리자 관련 필드가 추가되었을 때 사용자 입력 대상으로 노출되는 것을 방지하기 위한 목적

<br>

<details>
  <summary><strong>그 외 <code>Meta</code> 클래스 속성</strong></summary>

  #### 3. `exclude`

  Form에 포함하지 않을 필드 지정
  
  ```python
  class Meta:
    model = Article
    exclude = ['created_at', 'updated_at'] # 명시적으로 exclude에 추가하지 않아도 기본적으로 포함되지 않는 필드이지만 이해를 돕기위해 작성
  ```  

  <br>

  #### 4. `widgets`, `labels`, `error_messages`

  Model Class를 기반으로 자동 생성되는 Form Field의 설정을 변경 가능

  ```python
  class ArticleModelForm(forms.ModelForm):

    class Meta:
      model = Article
      fields = ['title', 'content']

      labels = {
        'title': '제목',
        'content': '내용',
      }

      widgets = {
        'title': forms.TextInput(
          attrs = {
            'placeholder': '제목을 입력하세요'
          }
        ),
        'content': forms.Textarea(
          attrs = {
            'rows': 5
          }
        ),
      }

      error_messages = {
        'title': {
          'required': '제목을 입력해야 합니다.',
          'max_length': '제목은 최대 10자리 입니다.',
        }
      }
  ```   

</details>

<br>

### Model Form의 Unbound Form 과 Bound Form

ModelForm 역시 Django Form과 동일하게 UnBound Form과 Bound Form으로 구분 가능

```python
# Unbound ModelForm
form = ArticleModelForm()

# Bound ModelForm
form = ArticleModelForm(request.POST)

# 기존 Model Instance를 ModelForm에 전달하는 방법
article = Article.objects.get(pk=1)

# Unbound ModelForm 이면서 기존 Model Instance 정보 전달 (초기 표시값으로 활용)
# instance를 전달하더라도 data, files 를 바인딩 하지 않았다면 Unbound Form
form = ArticleModelForm(instance=article) 
```

|생성 방법|상태|목적|
|---|---|---|
|`ArticleModelForm()`|Unbound|생성 페이지 제공|
|`ArticleModelForm(request.POST)`|Bound|신규 데이터 검증|
|`ArticleModelForm(instance=article)`|Unbound|수정 페이지 제공|
|`ArticleModelForm(request.POST, instance=article)`|Bound|수정 데이터 검증|

<br>

### ModelForm의 유효성 검증

ModelForm 또한 `is_valid()` 를 통해 유효성 검증 수행

```python
form = ArticleModelForm(request.POST)

if form.is_valid():
  print(forms.cleaned_data)
```

<br>

### ModelForm의 `save()` 메서드

ModelForm의 가장 대표적인 특징 = `save()` 메서드 제공

```python
form = ArticleModelForm(request.POST)

if form.is_valid():
  article = form.save()
```

`form.save()` 는 검증된 데이터를 기반으로 구성된 Model Instance를 DB에 저장하고, 해당 Model Instance 반환

<br>

#### 1. `save(commit=True)`

```python
article = forms.save(commit=True)
```

`commit` 의 기본값은 `True` 이므로 다음 두 코드는 동일하게 동작

```python
article = form.save()

article = form.save(commit=True)
```

Model Instance를 DB에 저장하고 해당 Instance 반환

<br>

#### 2. `save(commit=False)`

```python
article = form.save(commit=False)
```

DB에 해당 시점에 아직 저장하지 않고 Model Instance 반환

이후 추가 작업 수행 후 `save()` 호출 가능

`save(commmit=False)` 사용 예시:

```python
# articles/models.py
class Article(models.Model):
  user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE
  ) # Model Class에서 참조하는 User 정보

  title = models.CharField(max_length=10)
  content = models.TextField()
```

```python
# articles/forms.py
class ArticleModelForm(forms.ModelForm):

  class Meta:
    model = Article
    fields = ['title', 'content']
```

작성자 정보는 클라이언트가 직접 입력하는 데이터 아님

서버에서 결정하는 사항 : Form Field에 포함하지 않음

```python
# articles/views.py
form = ArticleModelForm(request.POST)

if form.is_valid():

  # 아직 DB에 저장하지 않은 Model Instance 반환
  article = form.save(commit=False)

  # 서버에서 작성자 정보 설정
  article.user = request.user

  # DB에 최종 저장
  article.save()
```

<br>

#### 3. `save(commit=True)` vs `save(commit=False)`

![commit 속성 차이에 따른 동작](./images/06_ModelForm%20save%20commit%20속성에%20대한%20차이.png)

|구분|`commit=True`|`commit=False`|
|---|---|---|
|Model Instance|O|O|
|즉시 DB 저장|O|X|
|저장 전 추가 작업|별도 처리 필요|가능|
|Model Instance의 `save()` 직접 호출|불필요|최종 저장 시 필요|

<br>

### Django ModelForm 사용 활용 예시


```python
# articles/views.py
from django.shortcuts import render, redirect, get_obejct_or_404
from .forms import ArticleModelForm
from .models import Article

# 1. 데이터 생성
def create(request):
  if request.metho == 'POST':

    # Bound Model Form 객체 생성
    form = ArticleModelForm(request.POST)

    # 데이터 유효성 검증
    if form.is_valid():

      # Model Instance 저장 및 반환
      article = form.save()

      return redirect(
        'articles:detail', article.pk
      )
  else:

    form = ArticleModelForm()
  
  context = {
    'form': form
  }

  return render(request, 'articles/create.html', context)

# 2. 데이터 수정 
def update(request, article_pk):

  # 수정할 기존 Model Instance 조회
  article = get_object_or_404(
    Article, pk=article_pk
  )

  if request.method == 'POST':

    # 기존 Model Instance와 입력 데이터 전달
    form = ArticleModelForm(
      request.POST,
      instance = article
    )

    if form.is_valid():

      # 기존 Model Instance 수정 및 저장
      form.save()

      return redirect(
        'articles:detail', article.pk
      )
  
  else:

    # 기존 데이터를 초기값으로 사용하는 경우
    # UnBound Model Form
    form = ArticleModelForm(instance=article)

  context = {
    'form': form,
    'article': article
  }

  return render(request, 'articles/edit.html', context)
```

![instance 전달 여부에 따른 save 동작 방식 차이](./images/07_ModelForm%20instance%20포함%20여부에%20따른%20save%20동작%20방식.png)

기존 게시글을 수정하고자 하는 상황에서는 `instance` 전달을 하지 않는 경우 새로운 게시글이 생성 (의도한 작업과 결과가 다를 수 있음 주의)

<br>

### Django ModelForm을 사용하는 경우

**ModelForm**은 사용자의 **입력 데이터가 특정 Model Class의 필드와 직접적으로 대응**하고, 해당 **데이터를 DB에 생성하거나 수정하는 경우에 적합**

|기능|적합한 이유|
|---|---|
|게시글 작성|Article Model 데이터 생성|
|게시글 수정|기존 Article Model 데이터 수정|
|댓글 작성|Comment Model 데이터 생성|
|상품 등록|Product Model 데이터 생성|
|회원 프로필 수정|User Model 또는 Profile Model 데이터 수정|
|소비 내역 등록|Expense Model 데이터 생성|

<br>
<hr>
<br>

## 4. Django Form과 ModelForm 공통점

Form 과 ModelForm은 **서로 완전히 독립적인 기능을 제공하는 클래스 아님**

ModelForm은 일반적인 Form 처리 기능에 Model 연동 기능이 추가된 형태

<br>

### 공통 제공 기능

|공통 기능|설명|
|---|---|
|Form Field|입력 데이터의 종류 및 검증 규칙 정의|
|Widget|HTML 입력 요소 표현|
|HTML 렌더링|Form 객체를 기반으로 HTML 생성|
|Bound Form|입력 데이터가 바인딩된 Form 객체|
|Unbound Form|입력 데이터가 바인딩되지 않은 Form 객체|
|`is_bound`|데이터 바인딩 여부 확인|
|`is_valid()`|데이터 유효성 검증|
|`cleaned_data`|정제된 데이터 접근|
|`errors`|유효성 검증 에러 정보 접근|
|`initial`|입력 폼 초기값 설정|
|`clean_<field_name>`|특정 필드의 추가 검증|
|`clean()`|Form 전체의 추가 검증|
|`request.FILES`|파일 입력 데이터 바인딩|
|Validator|사용자 정의 검증 규칙 적용|

<br>

### 공통적인 View 함수의 처리 구조

![View 함수의 처리 구조](./images/08_Form%20&%20ModelForm%20공통%20View%20함수%20처리%20구조.png)

<br>
<hr>
<br>

## 5. Django Form과 ModelForm 차이점

### 전체 비교

|비교 항목|Django Form|Django ModelForm|
|---|---|---|
|상속 클래스|`forms.Form`|`forms.ModelForm`|
|주요 목적|입력 데이터 처리|입력 데이터 처리 및 Model 연동|
|Model 의존성|없음|특정 Model 참조|
|Form Field 정의|직접 정의|Model 기반 자동 생성 및 직접 정의|
|Meta 클래스|불필요|Model 연동 설정에 사용|
|Model 유효성 검증|직접 구현|지원|
|Model Instance 구성|직접 처리|지원|
|`save()`|기본 제공 X|기본 제공|
|`save(commit=False)`|기본 제공 X|기본 제공|
|`save_m2m()`|기본 제공 X|조건에 따라 지원|
|`instance` 매개변수|기본 제공X|지원|
|DB 데이터 생성 및 수정|직접 구현|`save()` 활용|

<br>

### Form Class 정의 방식 차이

```python
# 1. Djang Form
class Article(forms.Form):
  title = forms.CharField(max_length=10)
  content = forms.CharField(widget=forms.Textarea)

# 2. Djang ModelForm
class ArticleModeForm(forms.ModelForm):
  class Meta:
    model = Article
    fields = ['title', 'content']
```

<br>

### 유효성 검증 범위 차이

![유효성 검증 범위 차이](./images/09_Form%20&%20Model%20Form%20유효성%20검증%20범위%20차이.png)

<br>

### 데이터 저장 처리 방식 차이

![데이터 저장 처리 방식 차이](./images/10_Form%20&%20ModelForm%20데이터%20저장%20처리%20방식%20차이.png)

