## 1. Static files (정적 파일)

웹 애플리케이션에서 **서버가 요청**마다 동적으로 생성하지 않고, **기존 파일의 내용을 그대로 제공하는 파일**

대표적인 Static files

|종류|역할|예시|
|---|---|---|
|CSS|웹 페이지의 디자인 및 레이아웃|`style.css`|
|JavaScript|웹 페이지의 동작 및 상호작용|`main.js`|
|Image|로고, 아이콘, 배경 이미지|`logo.png`|
|Font|웹 페이지 글꼴|`font.woff2`|

- 정적 파일이라고 해서 파일을 수정할 수 없다는 뜻이 아님
- HTTP 요청을 처리할 때마다 파일의 내용을 새롭게 생성하지 않는다는 의미

<br>

### Static Files의 요청 및 응답 과정

HTML 내부에 CSS 파일 연결 상황:

```html
<link ref="stylesheet" href="/static/articles/style.css">
```

![HTML 문서에서 Static files 가져오는 동작](./images/01_HTML에서%20Static%20files%20가져오는%20동작.png)

HTML과 CSS는 하나의 HTTP 응답으로 전달되는 것이 아닌 각각 별도의 HTTP 요청과 응답을 통해 전달됨

<br>
<hr>
<br>

## 2. Django Template에서 Static files 사용하기

Django Template Language(DTL)에서는 `static` 템플릿 태그를 사용해 정적 파일의 URL을 생성 가능

```html
{% load static %}

<!DOCTYPE html>
<html>
<head>
    <link ref="stylesheet"
            href="{% static 'articles/style.css' %}">
</head>
<body>
    <h1>Hello Django</h1>

    <img src="{% static 'articles/logo.png' %}">

    <script src="{% static 'articles/main.js' %}"></script>
</body>
</html>
```

- `load static` : static 템플릿 태그를 사용하기 위한 라이브러리 로드
- `static` : 정적 파일에 접근할 수 있는 URL 생성
- [static tag](./images/02_static%20filed%20load.png)

URL을 직접 작성하는 대신 **템플릿 태그를 사용**하면 **정적 파일의 URL 설정이 변경되도라도** HTML **코드를 일일이 수정할 필요 없음**

<br>
<hr>
<br>

## 3. STATIC_URL

정적 파일에 접근하기 위한 URL의 접두사를 지정하는 설정

```python
STATIC_URL = '/static/'

# http://localhost:8000/static/articles/style.css URL을 통해 정적 파일에 접근 가능
# STATIC_URL 은 실제 파일 시스템의 경로가 아닌 URL 경로
```

<br>
<hr>
<br>

## 4. STATICFILES_DIRS

`STATICFILES_DIRS` 는 Django가 **각 App의 `static` 디렉터리 이외에 정적 파일을 추가적으로 탐색할 디렉터리 경로를 지정**하는 설정

Django는 기본적으로 `INSTALLED_APPS` 에 등록된 각 App 내부의 `static` 디렉터리 탐색

하지만 App 외부에 존재하는 정적 파일 디렉터리는 기본적으로 탐색하지 않기 때문에 `STATICFILES_DIRS` 를 통해 추가 탐색 경로 지정

```python
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
```

![STATICFILES_DIRS](./images/03_Static%20files%20추가%20경로.png)

- `articles/static/` : articles App에서 관리하는 정적 파일
- `accounts/static/` : accounts App에서 관리하는 정적 파일
- `static/` : 프로젝트 전체에서 공통으로 관리하는 정적 파일

프로젝트 전체에서 사용하는 로고, 공통 CSS, JavaScript 등을 특정 App에 종속시키지 않고 관리하기 위해 `STATICFILES_DIRS` 사용

<br>

### 정적 파일 탐색 과정

Diango는 기본 설정에서 `FileSystemFinder` 와 `AppDirectoriesFineder` 를 통해 정적 파일 탐색

![정적 파일 탐색 과정](./images/04_Static%20files%20탐색%20과정.png)

|Finder|역할|
|---|---|
|`FileSystemFinder`|`STATICFILES_DIRS` 에 지정된 디렉터리를 탐색|
|`AppDirectoriesFinder`|등록된 각 App 내부의 `static` 디렉터리를 탐색|

