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
# settings.py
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
# settings.py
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

<br>
<hr>
<br>

## 5. STATIC_ROOT

Django 프로젝트 내 여러 디렉터리에 **흩어져 있는 정적 파일을 하나의 디렉터리에 수집**하기 위한 설정

```python
# settings.py
STATIC_URL = 'static/'

STATICFIELS_DIRS = [
    BASE_DIR / 'static',
]

STATIC_ROOT = BASE_DIR / 'staticfiles'
```

```bash
python manage.py collectstatic
```

- `collectstatic` 은 원본 파일을 이동시키는 것이 아니라. **지정된 수집 디렉터리를 복사하는 방식으로 동작**
- [정적 파일 수집 과정](./images/05_STATICROOT%20정적파일%20수집%20과정.png)

<br>

### STATIC_ROOT 필요성

개발 환경에서는 일반적으로 `DEBUG=True` 상태에서 Django의 `runserver` 가 정적 파일을 제공

하지만 **실제 배포 환경에서는 일반적으로 `DEBUG=False` 로 설정**하고, **Nginx 등의 웹 서버를 통해 정적 파일 제공**

|구분|개발 환경|배포 환경|
|---|---|---|
|DEBUG|True|False|
|정적 파일 제공|Django 개발 서버|Nginx, CDN, WhiteNoise 등|
|STATIC_ROOT|일반적으로 불필요|일반적인 수집·배포 방식에서 필요|
|collectstatic|일반적으로 불필요|일반적인 수집·배포 방식에서 필요|

<br>

### 주의 사항

`STATICFIELS_DIRS` 와 `STATIC_ROOT` 에는 동일한 디렉터리를 지정하면 안됨

- `STATICFIELS_DIRS` : 정적 파일의 **탐색 대상**
- `STATIC_ROOT`: 정적 파일의 **수집 목적지**

<br>
<hr>
<br>

## 6. Media fiels

Media files(미디어 파일)은 **사용자가 웹 애플리케이션을 이용하는 과정**에서 **업로드하는 파일 의미**

대표적인 예시:

- 사용자 프로필 이미지
- 게시글 첨부 이미지
- 동영상 및 음성 파일
- PDF 및 문서 파일

Django에서는 이러한 파일을 `FileField` 또는 `ImageField`를 통해 관리 가능

<br>

### Static Files와 Media Files의 차이

|구분|Static Files|Media Files|
|---|---|---|
|제공 주체|개발자|사용자|
|생성 시점|개발 과정|서비스 이용 과정|
|저장 경로 설정|`STATIC_ROOT`|`MEDIA_ROOT`|
|URL 설정|`STATIC_URL`|`MEDIA_URL`|
|템플릿 접근|`static` 태그|파일 필드의 `.url`|
|collectstatic 대상|O|X|

<br>
<hr>
<br>

## 7. MEDIA_ROOT

사용자가 업로드한 파일을 실제 파일 시스템의 어느 디렉터리에 저장할 것인지 지정하는 설정

```python
# settings.py
MEDIA_ROOT = BASE_DIR / 'media'
```

프로젝트 구조:

```text
static_files/
├── articles/
├── firstpjt/
│   └── settings.py
├── media/
│   └── images/
│       └── example.jpg
└── manage.py
```

기본 파일 시스템 저장소를 사용한다면 업로드된 파일은 `media` 디렉터리 내부에 저장됨

<br>
<hr>
<br>

## 8. MEDIA_URL

저장된 Media Files에 클라이언트가 URL을 통해 접근할 수 있도록 사용하는 URL 접두사

```python
# settings.py
MEDIA_URL = 'media/'
```

예시:

```text
# Media File 실제 저장 위치
media/images/example.jpg

# Media File 접근 URL
http://127.0.0.1:8000/media/images/example.jpg
```

<br>
<hr>
<br>

## 9. URL Patter 설정

개발 환경에서 Django가 Media Files을 제공할 수 있도록 프로잭트의 `urls.py` 설정 필요

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 기존 URL 패턴
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

해당 설정을 통해 `MEDIA_URL`로 들어온 요청은 `MEDIA_ROOT`에 저장된 파일과 연결

단, 해당 방식은 `DEBUG=True` 인 개발 환경에서 사용하기 위한 방식.

<br>
<hr>
<br>

## 10. Model에서 Media Files 관리하기

|필드|설명|
|---|---|
|`FileField`|일반적인 파일 업로드 관리|
|`ImageField`|이미지 파일 업로드를 관리하고 이미지 유효성을 검증|

<br>

### ImageField 사용 예시

```python
from django.db import models

class Article(models.Model):
    title = models.CharField(max_lenth=10)
    content = models.TextField()
    image = models.ImageField(
        upload_to='images/',
        black=True
    )
```

#### 주요 옵션

- `upload_to='images/'`: 저장소의 기본 경로를 기준으로 하위 저장 경로 지정
- `blank=True`: 해당 필드를 필수 입력값으로 요구하지 않음

#### 주의 사항

- `ImageField`를 사용하려면 Pillow 라이브러리 필요

```bash
pip install Pillow

python manage.py makemigrations
python manage.py migrate
```

<br>
<hr>
<br>

## 11. Media File을 통해 저장된 파일의 저장 방법

기본적으로 Django는 **이미지 파일 자체**를 데이터베이스에 **저장하지 않음**

**파일은 파일 저장소에 저장하고, 데이터베이스에는 해당 파일의 상대 경로를 저장**

![Media Files을 통해 저장되는 값](./images/06_Media%20Files의%20DB%20저장%20값.png)

<br>
<hr>
<br>

## 12. Media Files 업로드 방법

#### 1. HTML Form 설정

```html
<form action="{% url 'articles:create' %}"
    method="POST"
    enctype="multipart/form-data">

    {% csrf_token %}

    {{ form }}

    <button type="submit">게시글 작성</button>
</form>
```

파일을 서버에 전송하려면 `enctype="mulitpart/form-data"` 지정해야 함

|enctype|설명|
|---|---|
|`application/x-www-form-urlencoded`|기본값, 일반적인 폼 데이터 전송|
|`multipart/form-data`|일반 데이터와 파일 데이터를 함께 전송|

<br>

#### 2. Django View 설정

```python
def create(request):
    if request.method == 'POST':
        form = ArticleForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            article = form.save()
            return redirect('articles:detail', article.pk)

    else:
        form = ArticleForm()

    context = {
        'form': form,
    }

    return render(request, 'articles/create.html', context)
```

|속성|포함되는 데이터|
|---|---|
|`request.POST`|제목, 내용 등 입력 폼 데이터|
|`request.FILES`|이미지, 문서 등 업로드된 파일 데이터|

**파일을 포함하는 ModelForm을 처리할 때는 두 데이터를 모두 전달해야 함**

<br>
<hr>
<br>

## 13. 업로드된 이미지 출력

Django Template에서 이미지 필드의 `.url` 속성을 이용해 접근

```html
{% if article.image %}
    <img src="{{ article.image.url }}" alt="게시글 이미지">
{% endif %}
```

`article.image` 제공 주요 속성

|속성|반환값 예시|
|---|---|
|`article.image.name`|`image/example.jpg`|
|`article.image.path`|`/프로젝트경로/media/images/example.jpg`|
|`article.image.url`|`/media/images/example.jpg`|
|`article.image.size`|파일 크기(Byte)|

이미지가 존재하지 않는 상태에서 `.url` 에 접근하면 오류 발생할 수 있으므로 `if` 문으로 파일 존재 여부에 따라 분기

<br>
<hr>
<br>

## 14. Media Files 전체 동작 과정

![Media Files 전체 동작 과정](./images/07_Media%20Files%20전체%20동작%20과정.png)

<br>
<hr>
<br>

## 15. Django Model Field의 `upload_to`

### `upload_to` 란

`upload_to` 는 Django Model의 `FileField`와 `ImageField` 에서 사용하는 옵션으로, **파일 저장소의 기본 경로를 기준**으로 업로드된 파일을 **어느 하위 경로에 저장할 것인지 지정**하는 옵션

```python
class Article(model.Model):
    image = models.ImageField(
        upload_to='images/'
    )
```

Django의 기본 파일 시스템 저장소를 사용한다면 `MEDIA_ROOT`를 기준으로 저장 경로 결정


```python
# settings.py

MEDIA_ROOT = BASE_DIR / 'media'
MEDIA_URL = 'media/'
```

즉, `upload_to` 자체가 절대적인 파일 저장 경ㄹ를 지장하는 것이 아니라, **저장소의 기본 경로를 기준으로 상대적인 저장 경로를 지정**

<br>

### `upload_to` 지정 방법

|방식|예시|
|---|---|
|고정 문자열|`upload_to='images/'`|
|날짜 형식 문자열|`upload_to='image/%Y/%m/%d'`|
|호출 가능한 객체(Callable)|`upload_to=image_upload_path`|

<br>

#### 1. 고정 문자열 방식

모든 파일을 동일한 디렉터리에 저장하는 방식

```python
class Article(models.Model):
    image = models.ImageField(
        upload_to='articles/images/'
    )
```

[고정 문자열 방식 사용 시 파일 저장 결과](./images/08_upload_to%20고정%20문자열%20결과.png)

<br>

#### 2. 날짜 형식 문자열 방식

`upload_to` 는 Python의 `strftime()` 날짜 형식 지원

```python
class Article(model.Model):
    image = models.ImageField(
        upload_to='images/%Y/%m/%d/'
    )
```

|지정자|의미|예시|
|---|---|---|
|`%Y`|4자리 연도|2026|
|`%m`|2자리 월|12|
|`%d`|2자리 일|24|
|`%H`|시간|19|
|`%M`|분|30|

[날짜 형식 문자열 방식 사용 시 파일 저장 결과](./images/09_upload_to%20날짜%20형식%20문자열%20방식%20결과.png)

<br>

#### 3.Callable(호출 가능한 객체) 방식

`upload_to` 에는 문자열뿐만 아니라 함수같은 Callable 객체 전달 가능

이를 통해 **Model 인스턴스의 정보에 따라 동적으로 저장 경로 결정 가능**

```python
def image_upload_path(instance, filename):
    return f'articles/{instance.user.pk}/{filename}'

class Article(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to=image_upload_path
    )
```

Django는 파일의 저장 경로를 생성할 때 해당 함수를 호출하면서 두 개의 인자를 전달

|매개변수|설명|
|---|---|
|`instance`|파일 필드를 가지고 있는 Model 인스턴스|
|`filename`|업로드된 파일 이름|

예시:

```python
'articles/3/example.jpg'
```

최종 저장 경로

```txt
media/articles/3/example.jpg
```

<br>

#### 동일한 이름의 파일을 업로드 시

기본 `FileSysteStorage` 에서는 동일한 경로에 동일한 이름의 파일이 존재하는 경우 **새로운 파일명을 생성**

파일명 충돌 처리 방식은 `upload_to`가 아닌 Storage의 설정과 구현에 따라 결정됨

<br>
<hr>
<br>

## 16. AWS 인프라 이해

### 1. AWS란?

**AWS(Amazon Web Service)**는 아마존에서 제공하는 클라우드 컴퓨팅 플랫폼

기발자가 서버, 데이터베이스, 스토리지, 네트워크 등 IT 인프라를 직접 구매하고 관리하지 않고, 인터넷을 통해 필요한 자원을 이용할 수 있도록 제공하는 서비스

**AWS**는 단순히 서버를 빌려주는 서비스가 아닌, **웹 서비스를 구축하고 운영하는 데 필요한 다양한 인프라를 제공하는 플랫폼**

<br>

#### Region (리전)

AWS의 데이터센터들이 구축되어 있는 독립적인 지리적 영역

|리전|리전 코드|
|---|---|
|서울|`ap-northeast-2`|
|도쿄|`ap-northeast-1`|
|싱가포르|`ap-southeast-1`|
|미국 버지니아 북부|`us-east-1`|

사용자의 위치와 가까운 리전을 선택하면 네트워크 지연 시간을 줄이는데 유리

<br>

#### Availability Zone (AZ, 가용 영역)

하나의 리전 내부에 존재하는, 물리적으로 분리된 하나 이상의 데이터센터로 구성된 영역

각 AZ는 독립적인 전력, 냉각, 네트워크 인프라를 갖추고 있음

여러 AZ에 서비스를 분산하여 배치하면 특정 AZ에서 장애가 발생하더라도 다른 AZ의 자원을 통해 서비스를 유지하도록 설계가능

<br>

#### Edge Location (엣지 로케이션)

사용자와 가까운 위치에서 콘텐츠를 전달하기 위한 네트워크 거점

<br>
<br>

### 2. 컴퓨팅 인프라

<br>

#### EC2 (Elastic Compute Cloud)

AWS에서 **가상 서버**를 생성하고 사용할 수 있도록 제공하는 서비스

EC2 인스턴스를 생성할 때 운영체제, CPU, 메모리, 스토리지 등을 선택 가능

<br>

### EBS (Elastic Block Store)

EC2 인스턴스에 연결하여 사용할 수 있는 블록 스토리지 서비스

EC2라는 가상 컴퓨터에 연결하는 디스크

- 운영체제 저장
- 애플리케이션 코드 저장
- 파일 및 로그 저장

<br>
<br>

## 3. 데이터베이스 및 스토리지 인프라

### RDS (Relational Database Service)

관계형 데이터베이스를 AWS에서 관리형 서비스로 제공하는 서비스

PostgreSQL, MySQL, MariaDB, Oracle 등의 데이터베이스 엔진 지원

RDS 사용 시 데이터베이스 백업, 복구, 하드웨어 관리, 일부 소프트웨어 유지보수 등을 AWS에 위임 가능

다만 데이터베이스 설계, SQL 성능 최적화, 접근 권한 등은 개발자가 관리

<br>

### S3 (Simple Storage Service)

파일을 객체(Object) 단위로 저장하는 객체 스토리지 서비스

<br>
<br>

## 4. 네트워크 인프라

### 1. VPC (Virtual Private Cloud)

AWS 내부에서 사용자가 논리적으로 격리된 가상 네트워크를 구축할 수 있도록 제공하는 서비스

AWS 내부에 서비스 운영을 위한 개인적인 네트워크 구성

<br>

### 2. Subnet (서브넷)

VPC의 IP 주소 범위를 더 작은 네트워크 영역으로 분리하는 것

- Public Subnet: 인터넷 게이트웨이로 연결되는 직접적인 라우팅 경로가 있는 서브넷
- Private Subnet: 인터넷 게이트웨이로 연결되는 직접적인 라우팅 경로가 없는 서브넷

<br>

### 3. Internet Gateway (IGW)

VPC와 인터넷 간의 통신을 가능하게 하는 구성 요소

<br>

### 4. NAT Gateway

주로 Private Subnet 내부의 자원이 외부 인터넷으로 연결을 시작할 수 있도록 지원하는 서비스

<br>

### 5. Security Group

EC2, RDS 자원에 대한 인바운드 및 아웃바운드 트래픽을 제어하는 가상 방화벽
