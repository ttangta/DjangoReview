## 1. 학습 내용 요약

![Django Form 학습내용 요약](./images/01_Django%20Form%20학습내용%20요약.png)

1. Django가 제공하는 **Form**을 통해 입력 데이터가 정확한지 확인.
2. 입력된 정보를 자동으로 **Model Form** 클래스의 **`save()`** 메서드를 통해 데이터베이스에 저장하고, 사용자에게 결과를 응답
3. 사용자가 잘못된 정보를 입력하면 Django의 Form 클래스가 제공하는 **`is_valid()`** 메서드를 통해 자동으로 오류 메시지를 전달

<br>
<hr>
<br>

## 2. Django Form

**Django Form**은 **사용자로부터 데이터를 입력받기 위한 HTML 입력 양식을 생성**하고, 사용자가 **제출한 데이터에 대한 유효성 검증 및 정제 작업을 수행**하는 Django 기능

일반적으로 HTML의 `form`, `input`, `textarea` 등의 태그를 직접 작성하여 사용자로부터 데이터를 입력받을 수 있지만, 

Django Form을 사용하면 이러한 작업을 보다 효율적으로 관리할 수 있음

- HTML 입력 양식 생성 (Rendering)
- 사용자 입력 데이터 수신 및 결합 (Binding)
- 입력 데이터의 유효성 검증 (Validation)
- 입력 데이터의 정제 및 변환 (Cleaning)
- 유효성 검증 실패 시 오류 메시지 제공 (Error Handling)

<br>

### Django Form 사용 목적

![Django Form 미사용 vs 사용](./images/02_Django%20Form%20사용%20목적.png)

<br>

### Django Form Class 정의

일반적으로 **App 디렉터리 내부**에 **`form.py` 파일을 생성하여 Form Class 정의**

```python
# articles/forms.py

from django import forms

class ArticleForm(forms.Form):
  title = forms.CharField(
    max_length=10,
    label='제목' 
  )
  content = forms.CharField(
    widget=forms.Textarea,
    label='내용'
  )
```

|구성 요소|설명|
|---|---|
|`form.Form`|Django Form Class 정의하기 위한 부모 클래스|
|`title`, `content`|Form의 필드명|
|`CharField`|문자열 데이터를 입력받고 검증하는 From Field|
|`max_length`|입력 가능한 문자열의 최대 길이|
|`label`|HTML label에 표시할 문자열|
|`widget`|입력 양식을 표현할 HTML 요소를 결정|

Form Class를 정의한 후 객체를 생성하고 Template에 전달하면 HTML 입력 양식을 렌더링할 수 있음

```html
<!--Form Class의 렌더링 결과-->
<label for="id_title">제목: </label>
<input type="text" name="title" id="id_title" maxlength="10" required>
```

<br>

### Unbound Form 과 Bound Form

Django Form 객체는 검증할 데이터의 결합 여부에 따라 두 가지 상태로 구분

**1. Unbound Form (비결합 폼)**

검증할 데이터가 결합되어 있지 않은 Form 객체 | [Unbound Form 예시](./images/03_Unbound%20Form.png)

```python
form = ArticleForm()
```

일반적으로 사용자가 **입력 양식 페이지를 요청하는 GET 요청에서 사용**됨

<br>

**2. Bound Form (결합 폼)**

```python
form = ArticleForm(request.POST)
```

검증할 데이터가 결합되어 있는 Form 객체 | [Bound Form 예시](./images/04_Bound%20Form%20.png)

**Bound Form**은 `is_valid()` 메서드 등을 통해 **결합된 데이터에 대한 유효성 검증 및 정제 작업을 수행할 수 있음**

<br>

|구분|Unbound Form|Bound Form|
|---|---|---|
|데이터 결합|X|O|
|주요 목적|입력 양식 제공|입력 데이터 검증|
|일반적인 요청|GET|POST|
|객체 생성|`ArticleForm()`|`ArticleForm(request.POST)`|
|`is_bound`|False|True|
|유효성 검증 가능 여부|X|O|

GET, POST 요청 자체가 Form 객체의 상태를 결정하는 것은 아님. **검증할 데이터의 결합 여부가 기준**

<br>

### Django Form 주요 기능

**1. 데이터 결합 (Binding)**

사용자가 요청과 함께 전달한 데이터를 Form 객체에 결합하는 작업

```python
form = ArticleForm(request.POST)
```

이 시점에서는 데이터가 결합된 상태이며, 아직 반드시 유효성 검증이 완료된 것은 아님

<br>

**2. 유효성 검증 (Validation)**

Form Class에 정의된 필드의 조건에 따라 사용자가 제출한 데이터가 유효한지 검증하는 작업

```python
form.is_valid()
```

조건 검증 목록

|검증 조건|설명|
|---|---|
|`required=True`|필수 입력 여부|
|`max_length=100`|최대 문자열 길이|
|`min_length=5`|최소 문자열 길이|
|`EmailField`|이메일 형식 여부|
|`IntegerField`|정수로 변환 가능한 값인지 여부|

모든 검증 조건을 만족하면 `True`, 하나라도 만족하지 못하면 `False`

<br>

**3. 데이텉 정제 (Cleaning)**

**사용자가 제출한 데이터**를 **Python에서 사용하기 적절한 형태로 변환하거나 불필요한 값을 제거**하는 작업 | [데이터 정제 예시](./images/05_데이터%20정제.png)

정제된 데이터는 `cleaned_data` 속성을 통해 접근 가능

```python
if form.is_valid():
  title = form.cleaned_data['title']
  content = form.cleaned_data['content']
```

<br>

**4. 오류 처리 (Error Handling)**

유효성 검증에 실패한 경우 오류 메시지를 생성하고 관리하는 기능

유효성 검증에 실패한 Bound Form 객체를 다시 Template에 전달하면 기존 입력값과 오류 메시지를 함께 출력 가능

<br>

### Django Form 전체 동작 과정

![Django Form 동작 과정](./images/06_Django%20Form%20동작%20과정.png)

<br>
<hr>
<br>

## 3. Django Form 실습 활용

**1. Article Form Class 작성**

![ArticleForm Class 생성](./images/07_Article%20Form%20Class.png)

<br>

**2. `GET`요청 -> Unbound Form**

![Unbound Form 렌더링](./images/08_Unbound%20ArticleForm%20객체%20생성%20후%20Template%20전달.png)

<br>

**3. View 함수를 통해 렌더링된 Template 형태**

[Template 코드](./images/09_Unbound%20Form%20렌더링%20템플릿.png) | [실제 HTML 파일에서 렌더링 된 요소](./images/10_HTML%20렌더링%20결과.png)

<br>

**4. `POST` 요청 -> Bound Form 처리 View 함수**

![create view 함수 예시](./images/11_Bound%20Form%20활용%20DB%20데이터%20생성%20View%20함수.png)

<br>

**5. ArticleForm 유효성 검사 성공 & 실패 결과**

![Django Form 유효성 검증 성공](./images/12_Django%20Form%20is_valid%20True.gif)

![Django Form 유효성 검증 실패](./images/13_Django%20Form%20is_valid%20False.gif)

<br>
<hr>
<br>

## 4. Widgets

Widget(위젯)은 **Django Form의 필드**가 HTML에서 **어떤 입력 요소로 렌더링될지를 결정**하는 객체

Django Form 클래스에서 Field는 입력받을 데이터의 유형과 유효성 검증을 담당하고, **Widget은 해당 데이터를 입력받기 위한 HTML 요소의 형태와 속성 결정**

<br>

### Widget 사용하는 이유

```python
from django import forms

class ArticleForm(forms.Form):
  title = forms.CharField(max_length=10)
  content = forms.CharField()
```

`CharField` 의 기본 Widget은 `TextInput` 이므로 두 필드 모두 HTML에서 `input` 태그로 렌더링 된다

하지만 게시글의 내용은 한 줄이 아닌 여러 줄로 입력받는 것이 적절함

이때 `widget` 인자를 사용하면 HTML 입력 요소의 형태를 변경 가능

```python
from django import forms

class ArticleForm(forms.Form):
  title = forms.CharField(max_length=10)
  content = forms.CharField(widget=forms.Textarea())
```

`content` 필드는 여전히 `CharField` 이므로 문자열 데이터를 입력받고 검증하지만, HTML에서는 `textarea` 태그로 렌더링됨

즉, 데이터의 유형은 유지하면서 HTML 입력 요소의 형태를 변경할 수 있음

<br>

### Widget의 attrs 속성

Widget의 `attrs` 인자를 사용하면 렌더링되는 HTML 요소에 속성을 추가 가능

`attrs`는 딕셔너리 형태로 작성하며, Key는 HTML 속성명, Value는 HTML 속성값을 의미

```python
class ArticleForm(forms.Form):
  title = forms.CharField(
    max_length=10,
    label='제목',
    widget=forms.TextInput(
      attrs={
        'class': 'form-control',
        'placeholder': '제목을 입력하세요',
      }
    )
  )

  content = forms.CharField(
    label='내용',
    widget=forms.Textarea(
      attrs={
        'class': 'form-control',
        'placeholder': '내용을 입력하세요',
        'rows': 5,
      }
    )
  )
```

```html
<label for="id_title">제목: </label>
<input type="text" name="title"
      class="form-control"
      placeholder="제목을 입력하세요"
      maxlength="10"
      required
      id="id_title">

<label for="id_content">내용: </label>
<textarea name="content"
          class="form-control"
          placeholder="내용을 입력하세요"
          cols="40"
          rows="5"
          required
          id="id_content"></textarea>
```

<br>

### Field 와 Widget 차이점

|구분|Field|Widget|
|---|---|---|
|역할|데이터 정의 및 검증|HTML 입력 요소 표현 및 입력값 추출|
|담당 역할|데이터 처리|사용자 입력 인터페이스|
|작성 위치|Form 클래스의 필드|Field의 widget 인자|
|예시|CharField|TextInput|
|예시|IntegerField|NumberInput|
|예시|BooleanField|CheckboxInput|
|유효성 검증|O|X (서버 측 검증 기준)|

<br>
<hr>
<br>
