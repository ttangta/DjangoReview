## 1. ORM

Object-Relational Mapping 의 약어

**객체 지향 프로그래밍 언어의 객체와 관계형 데이터베이스의 데이터를 연결하는 기술**

ORM 사용 시 SQL을 직접 작성하는 대신 Python 클래스, 객체, 메서드 등을 이용해 데이터베이스 조회, 수정 가능

예를 들어 Django에서 게시글을 조회하는 두 코들르 비교 시

**SQL 직접 사용**

```SQL
SELECT *
FROM articles_article
WHERE id = 1;
```

<br>

**Django ORM 사용**

```python
article = Article.objects.get(id=1)
```

두 코드 모두 `id` 가 1인 게시글(데이터)를 조회

차이점은 개발자가 SQL을 직접 작성하는지, ORM을 통해 DB에 작업을 요청하는지에 있음

**ORM을 사용해도 실제 관계형 DB에서는 SQL이 실행됨**

<br>

### ORM의 이름의 의미

|용어|의미|Django|
|---|---|---|
|Object|프로그램에서 사용하는 객체|`Model Class` 객체|
|Relational|관계형 데이터베이스의 테이블과 데이터|`AppName_ModelClass` 테이블|
|Mapping|서로 다른 두 표현을 연결하는 것|객체의 클래스 필도와 DB의 열(Column) 연결|

<br>

### ORM 동작 과정

1. `Python 코드 > ORM` : QuerySet API(파이썬 코드)가 ORM으로 전달
2. `ORM > SQL 변환` : ORM이 이를 데이터베이스용 SQL 쿼리로 변환하여 데이터베이스에 전달
3. `DB 응답 > ORM` : 데이터베이스가 SQL 쿼리를 처리하고 결과 데이터를 ORM에 반환
4. `ORM -> QuerySet 변환` : ORM이 데이터베이스의 결과를 QuerySet (파이썬 객체) 형태로 변환하여 전달


단, **조회한 객체**(QuerySet or Model Instance)와 **실제 DB 테이블의 데이터**가 **동기화 되어 있는 것이 아님.**


<br>

### Django ORM의 주요 구성 요소

```python
# QuerySet : 조건에 맞는 결과가 0개, 1개, 여러 개일 수 있음
articles = Article.objects.filter(title='Django 학습')

# Article 객체 1개
article = Article.objects.get(pk=1)
```

|구성 요소|예시|역할|
|---|---|---|
|Model Class|`Article`|데이터 구조와 동작 정의|
|Manager|`objects`|Model을 대상으로 DB 작업을 시작하는 인터페이스|
|QuerySet|`filter()`의 반환값|조회 조건과 결과 집합을 표현|
|Model Instance|`article`|개별 게시글 객체|

<br>

### QuerySet과 Model Instance 상세

**QuerySet**은 데이터베이스에서 **조회할 조건과 그 결과 집합을 표현**하는 **Django ORM 객체**

일반적으로 QuerySet을 평가하면 조건에 일치하는 Model Instance들을 얻을 수 있음

<br>

**Model Instance**는 **Model Class로 생성한 개별 Python 객체.** **데이터베이스에서 조회한 경우**에는 **테이블의 행 하나에 대응**하며, 해당 데이터의 필드값에 접근하거나 값을 수정할 수 있음

|구분|QuerySet|Model Instance|
|---|---|---|
|역할|조회 조건과 결과 집합 표현|개별 데이터 표현|
|예시|`Article.objects.filter(pk=1)`|`Article.objects.get(pk=1)`|
|반환 객체|`Query Set`|`Article`|
|주요 사용|`filter()`, `order_by()`, 반복문|`article.title`, `save()`|
|DB 조회 시점|일반적으로 평가할 때 (지연 평가)|`get()` 호출 시|

<br>
<hr>
<br>

## 2. QuerySet API

QuerySet API는 **Django ORM에서 데이터베이스의 데이터를 조회, 생성, 수정, 삭제하고 조회 조건을 구성할 수 있도록 제공하는 메서드 및 기능의 집합**

SQL문을 직접 작성하지 않고 **Python 코드로 데이터베이스를 조작**할 수 있으며, **Django ORM**은 해당 코드를 데이터베이스에서 실행할 수 있는 **SQL문으로 변환**

```python
Article.objects.filter(title='Django')
```
```sql
SELECT * FROM articles_article
WHERE title = 'Django';
```

[QuerySet API 동작 흐름](./images/01_QuerySetAPI%20동작%20흐름.png)

<br>

### QuerySet API의 기본 구조

![QuerySet API 기본 구조](./images/02_QuerySetAPI%20기본구조.png)

|구성 요소|설명|
|---|---|
|`Article`|데이터베이스 테이블과 매핑되는 Model Class|
|`objects`|데이터베이스 쿼리 작업을 위한 기본 Manager 객체|
|`filter()`|조회 조건을 구성하는 QuerySet API 메서드|
|`title='Django'`|데이터 조회에 사용할 조건|

`objects` 는 QuerySet 자체가 아닌 **Manager 객체**
- Manager는 **Model Class와 데이터베이스 쿼리 작업을 연결하는 인터페이스** 역할, 대부분의 QuerySet 메서드 제공

<br>

### CRUD

**데이터베이스에 저장된 데이터를 관리**하기 위한 네 가지 기본적인 **데이터 처리 작업** 의미

![CRUD 작업](./images/03_CRUD%20작업%20도식화.png)

### CRUD와 SQL 관계

관계형 데이터베이스에서는 각각의 CRUD 작업을 수행하기 위한 SQL문 존재

|CRUD|의미|SQL|게시판 기능 예시|
|---|---|---|---|
|Create|생성|`INSERT`|게시글 작성|
|Read|조회|`SELECT`|게시글 조회|
|Update|수정|`UPDATE`|게시글 수정|
|Delete|삭제|`DELETE`|게시글 삭제|

<br>

### CRUD 실습

#### CRUD 작업에 사용할 Model Class 구성

![Article 모델 클래스](./images/04_Article%20Model%20Class.png)
[Migration 결과](./images/05_Article%20Model%20Class%20Migration%20결과.png)

#### 실습 전 사전 작업

```bash
pip install ipython
```
- 일판 파이썬 셀(명령창)보다 자동 완성 등 편리한 파이썬 작업 환경을 만들어주는 외부 도구

```bash
python manage.py shell

# -v 옵션
# 출력 상세도 설정 : 일반적인 정보 외에 더 많은 디버깅 정보나 진행 상황 메시지를 보여달라는 요청
python manage.py shell -v 2
```
- Django Shell 접속
  - Django 프로젝트의 코드를 명령창에서 바로 실행하고 테스트하는 파이썬 환경
  - Django 환경 내에서 실행되기 때문에 입력하는 **QuerySet API 구문이 실제 DB에 그대로 반영**됨
  - [Django Shell 접속 결과](./images/06_Django%20Shell%20접속%20결과.png)

<br>

**1. Create**

데이터 객체를 만드는(생성하는) 3가지 방법

1. 빈 객체 생성 후 값 할당 및 저장

```bash
# 특정 테이블에 새로운 행을 추가하여 데이터 추가

article = Article() # Article Model Class로 부터 article(instance) 생성
article # 값이 할당 되어 있지 않은 instance

article.title = 'first' # article instance 객체 title에 값 할당
article.content = 'django!' # article instance 객체 content에 값 할당

# save() 메서드 호출 이전이라 model instance 만 존재하고 DB에 값은 저장되지 않음

# save() 호출
articles.save()
```
[객체 생성 / 값 할당 / save](./images/07_Create%201번_%20빈%20객체%20생성%20->%20값%20설정%20->%20save.png)

<br>

2. 초기 값과 함께 객체 생성 및 저장

```bash
article = Article(title = 'second', content = 'django!') # Article Model Class를 통해 article 객체 생성 시 필드값 할당

article # 아직 DB에 데이터로써 저장되어 있지 않음

article.save() # DB에 article 객체를 데이터로 저장

article # article instance의 필드 값이 데이터베이스 테이블의 행(Row)으로 저장

Article.objects.all() # Article Model Class와 매핑된 테이블의 모든 데이터를 조회
```

[객체 생성 & 값 할당 / save](./images/08_Create%202번_%20객체%20생성%20&%20필드%20값%20할당%20->%20save.png)

<br>

3. `crete()` 메서드로 한 번에 생성 및 저장

```bash
# 위 2가지 방법과 달리 Model Class Instance 생성과 동시에 DB 테이블에 저장. 생성된 객체가 반환
Article.objects.create(title= 'third', content='django!')
```

[객체 생성 & 값 할당 & DB 데이터 저장](./images/09_create%20메서드를%20통한%20객체%20생성%20&%20DB%20데이터%20저장%20동시%20진행.png)

<br>

**`save()` vs `create()`**

`save()`와 `create()` 를 사용하여 DB에 새로운 데이터를 저장 가능

두 메서드 모두 CRUD의 Create 작업을 수행할 수 있지만, **호출 대상과 Model Instance의 생성 및 저장 방식에 차이 존재**

|구분|`save()`|`create()`|
|---|---|---|
|메서드 분류|Model Instance 메서드|QuerySet API 메서드|
|호출 대상|Model Instance|Manager 또는 QuerySet|
|객체 생성|직접 생성|메서드 내부에서 생성|
|필드 값 할당|객체 생성 시 또는 생성 이후|메서드 호출 시|
|DB 저장|`save()` 호출 시|`create()` 호출 시|
|반환값|`None`|생성 및 저장된 Model Instance|
|CRUD 작업|Create, Update|Create|

<br>

**`save()` 메서드**

Model Instance의 필드 값을 데이터베이스에 저장하는 Model Instance 메서드

**Model Instance를 먼저 생성한 후 `save()` 메서드를 호출하여 데이터베이스에 저장**

[save Model Instance 메서드 동작 방식](./images/10_save%20메서드%20동작%20방식.png)

<br>

**`create()` 메서드**

**Model Instance의 생성, 필드 값 할당, 데이터베이스 저장을 한 번의 메서드로 호출로 수행**

[create QuerySet API 메서드 동작 방식](./images/11_create%20메서드%20동작%20방식.png)

<br>

**사용 목적에 따른 차이**

**`save()` 는 Create와 Update 모두 수행 가능**

`save()`는 새로운 **Model Instance를 저장항 때는 Create** 작업, 일반적으로 **이미 저장된 Model Instance의 필드 값을 변경하여 저장할 때는 Update** 작업 수행

```python
# Create 작업
article = Article(title='first', content='django!')
article.save() # INSERT

# Update 작업
article = Article.objects.get(pk=1)
article.title = 'updated'
article.save() # UPDATE
```

Model Instance를 생성한 이후 **추가적인 데이터 처리, 필드 값 변경, 유효성 검사 등을 진행한 뒤 저장해야 하는 경우 적합**


<br>

**`create()는 Create 작업만 수행**

`create()` 는 내부적으로 `force_insert=True` 옵션을 사용하기 때문에 **새로운 데이터를 생성하는 작업만 수행**

```python
article = Article.objects.create(
  title = 'first',
  contnt = 'django',
)
```
- 이미 존재하는 PK를 지정하여 `create()` 호출 시 새로운 데이터의 삽입 시도 -> PK 중복으로 인해 `IntegrityError` 발생 

**핵심 정리**

**`save()`**

- Model Instance 메서드
- Model Instance의 필드 값을 DB에 저장
- 객체 생성과 데이터 저장이 별개의 작업
- Create와 Update 작업 모두 수행 가능
- `None` 반환

**`create()`**

- QuerySet API 메서드
- Model Instance 생성, 필드 값 할당, 데이터베이스 저장을 한 번에 수행
- 내부적으로 `save(force_instance=True)` 사용
- 생성 및 저장된 Model Instance 반환

<hr>

**2. Read**

1. QuerySet 반환 메서드 : `all()`

전체 데이터 데이터 조회

```python
Article.objects.all()
```

2. QuerySet 반환 메서드 : `filter()`

주어진 매개변수와 일치하는 객체를 포함하는 QuerySet 반환

```python
Article.objects.filter(content='django!')

Article.objects.filter(title='abc')

Article.objects.filter(title='first')
```

[QuerySet 반환 메서드 all, filter 결과](./images/12_Read%20조회%20결과%20타입이%20QuerySet인%20메서드%20결과.png)

<br>

3. QuerySet을 반환하지 않는 메서드 : `get()`

주어진 매개변수와 일치하는 객체를 반환
- 매개변수와 일치하는 객체를 찾을 수 없는 경우 `DoesNotExist` 예외 발생 
- 둘 이상의 객체를 찾으면 `MultipleObjectsReturned` 예외 발생
- 이와 같은 특징을 가지고 있기 때문에 PK와 같이 고유성(Unique)을 보장하는 조회에서 사용

```python
Article.objects.get(pk=1)

Article.objects.get(pk=100)

Article.objects.get(content='django!')
```

[예외 없이 정확히 조건에 일치하는 데이터 존재 결과](./images/13_Read%20작업의%20get%20메서드%20성공%20결과.png) | [조회 조건에 해당하는 데이터 미존재 결과](./images/14_get%20매개변수에%20대한%20데이터가%20존재하지%20않는%20경우.png) | [조회 조건에 해당하는 데이터 2개 이상의 경우 결과](./images/15_get%20매개변수%20조회조건에%20대한%20결과가%202건%20이상인%20경우.png)

<br>

**`all`, `filter`, `get` 외 Read 주요 QuerySet API**

|메서드|설명|반환값|
|---|---|---|
|`exclude()`|조건을 만족하는 데이터를 제외하고 조회|QuerySet|
|`first()`|첫 번째 데이터 조회|Model Instance 또는 None|
|`last()`|마지막 데이터 조회|Model Instance 또는 None|
|`order_by()`|특정 필드를 기준으로 정렬|QuerySet|
|`count()`|조회 대상 데이터의 개수 반환|int|
|`exists()`|조회 대상 데이터의 존재 여부 반환|bool|

**QuerySet 반환 메서드의 작업과 지연 평가**

`all()`, `filter()`, `exclude()` 같이 QuerySet을 반환하는 메서드는 기본적으로 **지연 평가(Lazy Evaluation)** 적용

즉, QuerySet을 생성하는 시점에 SQL문을 즉시 실행하는 것이 아닌. 실제 조회 결과가 필요한 시점에 SQL문 실헹

[지연 평가 동작 방식](./images/16_지연평가%20동작.png)

<br>

**Field Lookup**

Field Lookup은 **Django ORM에서 데이터베이스의 데이터를 조회**할 때 **Model Field를 기준**으로 **구체적인 조회 조건을 지정**하는 
문법

데이터 크기 비교, 문자열 포함 여부, 특정 범위 등 다양한 조건 지정가능

SQL문의 `WHERE` 절에 해당하는 조건을 구성하는데 사용

**Filed Lookup 기본 문법**

![Field Lookup 기본 문법](./images/17_Field%20Lookup%20기본%20문법.png)

|구성 요소|설명|
|---|---|
|`field`|조회 조건을 적용할 Model Field|
|`__`|Field와 Lookup을 구분하는 구분자|
|`lookup`|데이터를 비교하는 방식|
|`value`|비교 대상이 되는 값|

**1. 일치 여부**

|Lookup|설명|
|---|---|
|`exact`|값이 정확히 일치|
|`iexact`|대소문자를 구분하지 않고 일치|

- `exact` 는 기본 Lookup이므로 생략 가능

**2. 문자열 비교**

|Lookup|설명|
|---|---|
|`contains`|특정 문자열 포함|
|`icontains`|대소문자 구분 없이 특정 문자열 포함|
|`startswith`|특정 문자열로 시작|
|`istartswith`|대소문자 구분 없이 특정 문자열로 시작|
|`endswith`|특정 문자열로 끝남|
|`iendswith`|대소문자 구분 없이 특정 문자열로 끝남|

**3. 크기 비교**

|Lookup|의미|SQL 연산자|
|---|---|---|
|`gt`|초과 (Greater Than)|`>`|
|`gte`|이상 (Greater Than or Equal)|`>=`|
|`lt`|미만 (Less Than)|`<`|
|`lte`|이하 (Less Than or Equal)|`<=`|

**4. 범위 및 집합 비교**

|Lookup|설명|
|---|---|
|`in`|지정한 값 중 하나와 일치|
|`range`|지정한 범위에 포함 (양쪽 경계 포함)|

**5. NULL 여부 비교**

`isnull` 은 특정 필드의 값이 `NULL` 인지 확인하는 Lookup

```python
# content가 NULL인 데이터 조회
Article.objects.filter(content__isnull=True)

# content가 NULL이 아닌 데이터 조회
Article.objects.filter(content__isnull=False)
```

**6. 날짜 및 시간 비교**

|Lookup|설명|
|---|---|
|`year`|연도 비교|
|`month`|월 비교|
|`day`|일 비교|
|`date`|날짜 비교 (DateTimeField)|
|`hour`|시간 비교|

<br>

**여러 Field Lookup 조건 사용**

**AND 조건**

하나의 `filter()` 메서드에 여러 조회 조건을 전달하면 모든 조건을 만족하는 데이터를 조회

```python
Article.objects.filter(
    title__contains='django',
    pk__gte=3
)
```

```sql
SELECT * FROM articles_article
WHERE title like '%django%'
AND id >= 3;
```

**OR 조건**

여러 조회 조건 중 하나 이상을 만족하는 데이터를 조회하려면 `Q` 객체 사용

```python
from django.db.models import Q

Article.objects.filter(
  Q(title__contains='django') |
  Q(title__contains='python')
)
```

```sql
SELECT * FROM articles_article
WHERE title LIKE '%django%'
OR title LIKE '%python%';
```

<hr>

**3. Update**

1. Model Instace 변수를 변경 후 save 메서드 호출

```python
# 수정할 인스턴스 조회
article = Article.objects.get(pk=1)

# Model Instance 변수 변경
article.title = 'byebye'

# 저장
article.save()
```

```sql
UPDATE articles_article
SET title = 'updated title',
  content = 'updated content'
WHERE id = 1;
```

- `save()` 는 PK가 없으면 새로 생성(INSERT), PK가 있으면 수정(UPDATE) 
- `save()`를 통해 Create와 Update 모두 수행
- [UPDATE 작업 수행 동작](./images/18_Update%20작업%20.png )

<br>

2. `update()` 메서드 사용

`update()` 는 QuerySet의 조회 조건을 만족하는 데이터를 Model Instance로 개별 조회하지 않고 **데이터베이스에서 직접 수정하는 메서드**

```python
# 1. 단일 데이터 수정
Article.objects.filter(pk=1).update(
  title = 'updated title'
)
```
```sql
UPDATE articles_article
SET title = 'updated title'
WHERE id = 1;
```

```python
# 2. 여러 데이터 수정
Article.objects.filter(pk__gte=2).update(
  content = 'updated content'
)

# 3. 전체 데이터 수정
Article.objects.all().update(
  content = 'updated content'
)
```
- `update()` 의 반환 값은 **수정 조건에 일치한 데이터의 개수(int) 반환**
- 조건을 만족하는 데이터가 존재하지 않는 경우 `0` 반환

<hr>

**4. Delete**

삭제하려는 데이터 조회 후 delete 메서드 호출

```python
# 삭제할 인스턴스 조회
article = Article.objects.get(pk=1)

# delete 메서드 호출 (삭제된 개수와 모듈별 삭제 개수가 튜플로 반환)
article.delete()

# 삭제한 데이터는 더이상 조회할 수 없음
Article.objects.get(pk=1) # DoesNotExist 에러 발생
```

[DELETE 작업 실제 모습](./images/19_Delete%20작업%20동작.png)

<br>
<hr>
<br>

## 3. ORM with view

View 함수에서 QuerySet API 활용하기
- 웹 페이지에 보여줄 데이터를 DB에서 가져올 때 사용
- 사용자가 입력한 새로운 데이터를 DB에 저장할 때 사용

1. 실습 코드 작성을 통한 '전체 게시글 조회' 기능 구현
2. 실습 코드 작성을 통한 '단일 게시글 조회' 기능 구현
3. 실습 코드 작성을 통한 '새로운 게시글 생성' 기능 구현
  - '게시글 생성'에 필요한 View 함수는 총 2개
  - 사용자 입력 데이터를 받을 페이지 렌더링
  - 사용자가 입력한 요청 데이터를 받아 DB에 저장
4. 실습 코드 작성을 통한 'article_pk 값의 게시글 삭제' 기능 구현
5. 실습 코드 작성을 통한 'article_pk 값의 게시글 수정' 기능 구현

<br>
<hr>
<br>

## 4. ORM과 QuerySet API를 사용하는 이유

### ORM을 사용하는 이유

![python - 관계형 데이터베이스](./images/20_파이썬과%20관계형%20DB.png)

**ORM(Object Relational Mapping)** 은 **객체 지향 프로그래밍 언어와 관계형 데이터베이스 사이의 데이터를 매핑**하여, **객체를 통해 데이터베이스를 조작할 수 있도록 하는 기술**

**ORM은 데이터 표현 방식의 차이를 연결하는 역할 수행**

|Python|관계형 데이터베이스|
|---|---|
|Model Class|Table|
|Model Field|Column|
|Model Instance|Row (Record)|
|Instance 필드값|Column Value|

**ORM을 사용하지 않는 경우**
- 개발자가 SQL문을 직접 작성하고 실행하며, 조회 결과도 직접 처리

```python
cursor.execute(
  'SELECT * FROM articles_article WHERE id = %s',
  [1]
)

article = cursor.fetchone()
```

**ORM을 사용하는 경우**
- Django ORM이 SQL문 생성, 실행 및 조회 결과의 객체 변환을 처리
```python
article = Article.objects.get(pk=1)
```

**ORM의 장점**

- 생산성 향상 : SQL문을 직접 작성해야 하는 작업 줄임
- 객체 중심의 데이터 관리 : Python 객체를 통해 데이터 조작
- 유지보수성 향상 : 데이터베이스 관련 코드를 일관된 Python 문법으로 작성
- 데이터베이스 의존성 감소 : 데이터베이스가 변경되더라도 많은 ORM 코드를 그대로 사용 가능
- 보안성 향상 : 일반적인 ORM 조회에서는 쿼리 매개변수 처리를 통해 SQL Injection 공격을 예방

<hr>

### QuerySet API를 사용하는 이유

![QuerySet API 동작 과정](./images/21_QeurySet%20API%20동작%20과정.png)

**QuerySet API**는 개발자가 **Django ORM을 통해 데이터베이스를 조회하고 조작할 수 있도록 제공되는 프로그래밍 인터페이스**

**QuerySet API**는 개발자가 **ORM의 기능을 사용하기 위한 구체적인 수단**

<br>

**일관된 문법으로 CRUD 작업 수행**

|CRUD|Django ORM 메서드|SQL|
|---|---|---|
|Create|`create()`, `save()`|INSERT|
|Read|`all()`, `get()`, `filter()`|SELECT|
|Update|`update()`, `save()`|UPDATE|
|Delete|`delete()`|DELETE|

<br>

**복잡한 조회 조건을 간결하게 작성**

```sql
SELECT * FROM articles_article
WHERE title LIKE '%django%'
AND id >= 3
ORDER BY id DESC;
```

```python
Article.obejcts.filter(
    title__contains='django',
    pk__gte=3
).order_by('-pk')
```

<br>

**메서드 체이닝 (Method Chaining)**

- QuerySet을 반환하는 메서드를 연속적으로 호출하여 조회 조건을 단계적으로 구성할 수 있음

```python
articles = Article.objects.all()

articles = articles.filter(pk__gte=2)

articles = articles.exclude(title='django')

articles = articles.order_by('-pk')
```

<br>

**지연 평가 (Lazy Evaluation)**

- **QuerySet**은 기본적으로 생성되는 시점에 SQL문을 실행하지 않고, **실제 조회 결과가 필요한 시점에 SQL문을 실행**
- 이를 통해 조회 조건을 구성하는 과정에서 불필요한 데이터베이스 접근을 줄일 수 있음

**ORM과 QuerySet API의 차이**

|구분|ORM|QuerySet API|
|---|---|---|
|개념|객체 관계 매핑 기술|OEM 기능을 사용하기 위한 인터페이스|
|목적|객체와 관계형 데이터베이스 연결|데이터베이스 조회 및 조작 요청|
|역할|SQL 생성, 실행, 데이터 매핑|조회 조건 및 방식 지정|
|관점|데이터베이스 조작을 처리하는 기술|개발자가 사용하는 메서드|
|예시|Django ORM|`all()`, `get()`, `filter()`, `update()`|

<br>

**ORM과 QuerySet API 사용 시 주의사항**

- ORM이 생성하는 SQL문이 **항상 최적화되어 있는 것은 아님**
- 잘못된 QuerySet API 사용은 불필요한 쿼리 실행이나  N+1 문제를 발생시킬 수 있다
- 복잡한 데이터베이스 작업에서는 SQL문을 직접 작성하는 것이 더 적합
- 효율적인 데이터베이스 조작을 위해서는 SQL, 인덱스, 트랜잭션 등에 대한 이해 필요

<br>
<hr>
<br>

## 5. HTTP 

브라우저와 서버가 "무엇을 요청했고, 어떤 결과를 받았는지"를 표현하는 통신 규약 (Protocol)

### 1. 브라우저와 Django 관계

- 클라이언트 : 요청을 보내는 쪽, 브라우저, 모바일 앱 등이 해당
- 서버 : 요청을 받고 응답하는 쪽, Django 애플리케이션은 서버 측에서 동작

Django가 만든 파이썬 코드가 브라우저로 전달되어 실행되는 것이 아님

**Django는 서버에서 파이썬 코드를 실행**하고, 그 **결과로 HTML이나 JSON 등을 만들어 브라우저에 보냄**

<br>

### 2. URL은 요청할 대상의 주소

```txt
http://localhost:8000/posts/?page=2
```

|부분|값|역할|
|---|---|---|
|스킴|`http`|사용할 통신 방식|
|호스트|`localhost`|접속할 컴퓨터|
|포트|`8000`|서버 컴퓨터에서 접속할 서비스의 포트|
|경로|`/posts/`|요청할 자원의 위치|
|쿼리 문자열|`page=2`|요청에 추가로 전달하는 조건|

- 내 컴퓨터의 8000번 포트에서 실행 중인 서비스에 게시글 목록의 2페이지를 요청

<br>

### 3. HTTP 요청의 구조

```HTTP
POST /posts/ HTTP/1.1
Host: localhost:8000
Content-Type: application/x-www-form-urlencoded
Cookie: sessionid=example123

title=Hello&content=My+first+post
```

**메서드 : 어떤 작업을 요청하는가?**

|메서드|일반적인 의미|게시판 예시|
|---|---|---|
|`GET`|자원 조회|게시글 조회|
|`POST`|데이터 제출 또는 작업 실행|게시글 작성|
|`PUT`|대상 자원의 표현 전체 교체|게시글 전체 교체|
|`PATCH`|대상 자원의 일부 수정|게시글 제목 수정|
|`DELETE`|대상 자원 삭제|게시글 삭제|

- 메서드만 쓴다고 해당 작업이 자동으로 실행되지는 않음
- Django 뷰에서 그 메서드에 맞는 동작을 구현해야 함

**헤더: 요청을 설명하는 부가 정보**

```HTTP
Content-Type: application/json
Accept: application/json
```

- 헤더에는 데이터 형식, 인증 정보, 쿠키 등 **요청을 처리하는 데 필요한 정보가 들어감**
- `Content-Type`: "내가 보내는 본문은 JSON이다."
- `Accept`: "응답은 JSON 형식으로 받고 싶다"
  - 다만 `Accept`를 보냈다고 서버가 반드시 해당 형식으로 응답하는 것은 아님. 서버가 지원하고 처리하도록 구현되어 있어야 함

**본문: 실제로 전달하는 데이터**

```HTTP
Content-Type: application/x-www-form-urlencoded

title=Hello&content=My+first+post

# JSON 형태의 본문
Content-Type: application/json

{"title": "Hello", "content": "My first post"}
```

- 게시글 작성이나 로그인처럼 서버에 데이터를 제출할 때 본문 사용

<br>

### 4. `request` 는 요청 정보를 담은 객체

```python
# views.py

def post_list(request):
  ...
```

|속성|의미|
|---|---|
|`request.method`|요청 메서드|
|`request.path`|요청 경로|
|`request.GET`|URL 쿼리 매개변수|
|`request.POST`|POST 요청의 일반적인 폼 데이터|
|`request.body`|요청 본문의 원시 바이트|
|`request.headers`|요청 헤더|
|`request.COOKIES`|요청에 포함된 쿠키|
|`request.FILES`|업로드된 파일

예시 요청:

```HTTP
POST /posts/?category=python HTTP/1.1
Content-Type: applcation/x-www-form-urlencoded

title=Django
```

```python
request.method # POST
request.GET.get('category') # python
request.POST.get('title') # Django 
```

<br>

### 5.  HTTP 응답이 구조

```HTTP
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8

<h1>게시글 목록</h1>
```

- `200` : 요청을 성공적으로 처리했음을 알려주는 상태 코드
- `Content-Type`: 본문은 UTF-8로 인코딩한 HTML
- `<h1>게시글 목록</h1>` : 브라우저가 해석해서 화면에 표시할 내용

Django에서도 다음 코드로 비슷한 응답 생성

```python
from django.http impprt HttpResponse

def hello(request):
  return HttpResponse("<h1>안녕하세요</h1>")
```

JSON 응답은 `JsonReponse`로 생성

```python
from django.http import JsonResponse

def post_detail(request):
  return JspnResponse({
    "id": 1,
    "title": "Http 공부",
  })
```

- **HTTP는** HTML만 주고받는 규칙이 아님. JSON, 이미지, 파일 등 **다양한 데이터 전달**

<br>

### 6. 상태 코드는 결과의 종류를 알려줌

|범위|의미|대표 예시|
|---|---|---|
|`1xx`|처리 과정에 관한 정보|`100 Continue`|
|`2xx`|성공|`200 OK`, `201 Created`|
|`3xx`|리다이렉트 또는 캐시 관련 처리|`302 Found`, `304 Not Modified`|
|`4xx`|요청 내용이나 접근 조건 등의 문제|`400`, `403`, `404`|
|`5xx`|서버가 요청 처리에 실패|`500`, `503`|

<br>

### 7. 요청 하나가 Django 안에서 처리되는 과정

1. URL 설정 : 어떤 뷰를 실행할지 결정
2. 뷰 : 요청을 처리하고 응답을 반환
3. 모델 : 데이터베이스의 데이터를 다룸
4. 템플릿 : 데이터를 넣어 HTML로 만듦
5. 미들웨어 : 여러 요청에 공통으로 필요한 기능 처리. (세션, 인증, CSRF 보호 등)

<br>

### 8. HTTP는 무상태

HTTP는 기본적으로 **각 요청 사이의 사용자 상태를 자동으로 기억하지 않음**

```txt
첫 번째 요청 : 로그인
두 번째 요청 : 내 게시글 조회
```

두 번째 요청이 왔을 때, **서버는 그 요청에 담긴 정보를 이용**해 **누구의 요청인지 다시 확인**

웹에서는 흔히 쿠키와 세션을 사용

**쿠키는 브라우저가 저장하고, 조건에 맞는 요청에 함께 보내는 데이터**

```HTTP
Set-Cookie: seesionid=abc123; HttpOnly; Path=/
```

서버가 위 헤더를 응답에 넣으면 브라우저가 쿠키를 저장할 수 있음 -> 이후 클라이언트의 요청에서는 다음처럼 전송

```HTTP
Cookie: sessionid=abc123
```

```일반 텍스트
브라우저: 세션 ID를 쿠키로 보관 (요청에 포함)

서버 : 세션 ID로 저장된 세션 조회 (로그인한 사용자 확인)
```

<br>
<hr>
<br>

## 6. GET Method 상세

GET Method는 HTTP Method 중 하나로, **클라이언트가 서버에 특정 리소스(데이터)의 조회를 요청**하기 위해 사용하는 HTTP 요청 방식

![GET 요청 동작 과정](./images/22_GET%20요청%20처리%20과정.png)

<br>

### GET Method 특징

**1. 데이터 전송 방식**

GET 요청에서는 일반적으로 **[URL의 쿼리 문자열(Query String)](./images/23_GET%20요청%20Query%20String%20.png)을 통해 클라이언트가 서버에 데이터를 전달**

Django에서는 **View 함수**의 매개변수이 **`request` 객체를 통해 전달받은 쿼리 문자열의 데이터에 접근**할 수 있음
- `request.GET` 은 URL의 쿼리 문자열을 Key-Value 형태로 관리하는 `QueryDict` 객체

```python
def search(request):
  title = request.GET.get('title')
  content = request.GET.get('content')
```

<br>

**2. 데이터 전송량의 제한**

**GET 요청**은 일반적으로 URL을 통해 데이터를 전달하기 때문에 **대량의 데이터를 전송하기에 적합하지 않음**

<br>

**3. 브라우저 히스토리**

브라우저에서 GET 요청을 통해 페이지를 이동하면 요청 URL이 브라우저의 방문 기록에 남을 수 있음

쿼리 문자열 역시 URL의 일부이므로 함께 기록될 수 있다.

```txt
/acounts/login/?username=id&password=1234
```

위와 같은 방식으로 요청을 전송하면 비밀번호가 URL에 노출되고 브라우저 방문 기록이나 서버 로그 등에 남을 수 있음

따라서 비밀번호와 같은 **민감한 정보는 GET 요청의 쿼리 문자열을 통해 전송되지 않아야 함**

<br>

**4 캐싱 (Caching)**

브라우저는 캐시 정책에 따라 GET 요청에 대한 응답을 로컬에 저장하고 재사용할 수 있다.
- 모든 GET 요청의 응답이 캐싱되는 것은 아님
- `Cache-Control` 등의 HTTP 헤더와 캐시 정책에 따라 달라짐

![GET 요청 캐싱](./images/24_GET%20요청%20캐싱.png)

- 페이지 로딩 시간 단축
- 서버의 요청 처리 부담 감소
- 네트워크 사용량 감소

<br>

**5. 안정성(Safe)과 멱등성(Idempotent)**

|특징|설명|
|---|---|
|안정성 (Safe)|요청의 목적이 서버의 리소스 상태를 변경하는 것이 아님|
|멱등성 (Idempotent)|**동일한 요청을 여러 번 전송**해도 **의도된 서버 상태에 미치는 효과가 동일**|

<br>
<hr>
<br>

## 7. POST Method

POST Method는 HTTP Method 중 하나로, **클라이언트가 서버에 데이터를 전달하고 해당 데이터에 대한 처리를 요청**하기 위해 사용하는 HTTP 요청 방식

**일반적으로 서버의 리소스 상태를 변경하는 작업에 사용**

![POST 요청 동작 과정](./images/25_POST%20요청%20처리%20과정.png)

<br>

### POST Method  특징

**1. 데이터 전송 방식**

POST 요청에서는 일반적으로 [HTTP Request의 Body(본문)](./images/26_POST%20요청%20HTTP%20Request%20Body.png)를 통해 클라이언트가 서버에 데이터를 전달.

Django에서는 HTML Form을 통해 전송된 POST 요청의 데이터에 `request.POST` 를 통해 접근할 수 있다.

```python
def create(request):
  title = request.POST.get('title')
  content = request.POST.get('content')
```

`request.POST` 는 POST 요청으로 전달된 폼 데이터를 Key-Value 형태로 관리하는 `QueryDict` 객체

단, 모든 HTTP Body의 데이터가 `request.POST`에 저장되는 것은 아님

|전송 데이터 형식|Django 접근 방법|
|---|---|
|HTML Form 데이터|`request.POST`|
|업로드된 파일|`request.FILES`|
|JSON 데이터|`request.body` 파싱해서 사용|

<br>

**2. 데이터 전송량의 제한**

**POST 요청**은 HTTP Body를 통해 데이터를 전달하기 때문에 **GET 요청에 비해 더 많은 양의 데이터를 전송할 수 있다.**

단, POST 요청의 데이터 전송량이 무제한인 것은 아님. (웹 서버 및 Django의 설정에 따라 요청 데이터의 크기 제한)

<br>

**3. 브라우저 히스토리**

POST 요청은 데이터를 HTTP Body를 통해 전달하기 때문에 전송한 데이터가 URL에 노출되지 않으며 일반적인 브라우저 방문 기록에도 Body 데이터가 URL의 일부로 기록되지 않음

<br>

**4. 캐싱 (Caching)**

POST 요청에 대한 응답은 일반적으로 브라우저에서 캐싱하여 재사용하지 않음

<br>
<hr>
<br>

## 8. CSRF (Cross-Site Request Forgery)

**CSRF는 Cross-Site Request Forgery(교차 사이트 요청 위조)**의 약자로, **사용자가 자신의 의지와 관계 없이 특정 웹사이트에 공격자가 의도한 HTTP 요청을 유도**하는 웹 보안 공격 기법

공격자가 사용자의 인증 정보를 직접 탈취하는 것이 아닌, 사용자가 이미 인증된 상태라는 점을 악용하여 **사용자의 권한으로 특정 작업을 수행하도록 만드는 공격**

- 사용자가 작성하지 않은 게시글 생성
- 사용자의 게시글 수정 및 삭제
- 사용자 계정 정보 변경
- 회원탈퇴
- 사용자가 의도하지 않은 결제 및 송금

### CSRF 공격이 가능한 이유

![브라우저 쿠키와 세션](./images/27_브라우저%20쿠키와%20세션.png)

Django 서버는 로그인에 성공한 사용자의 Session을 생성하고, 브라우저에 Session ID를 Cookie로 저장하도록 응답

이후 브라우저는 Cookie의 전송 조건을 만족하는 HTTP 요청을 전송할 때 해당 Cookie를 자동으로 포함

서버는 전달받은 Session ID를 통해 어떤 사용자가 요청을 전송했는지 식별

CSRF 공격은 브라우저가 인증에 사용되는 Cookie를 HTTP 요청에 자동으로 포함할 수 있다는 특징을 악용

<br>

### CSRF 공격 과정

![CSRF 공격 과정](./images/28_CSRF%20공격%20과정.png)

1. 사용자가 정상적인 웹사이트에 로그인하여 인증된 상태를 유지
2. **사용자가 공격자가 만든 악성 웹사이트에 접속**
3. 악성 웹사이트가 **사용자의 브라우저를 통해** 정상 웹사이트에 **위조된 HTTP 요청을 전송하도록 유도**
4. 브라우저가 Cookie 전송 조건에 따라 정상 웹사이트의 Session ID를 요청에 포함
5. **서버는 Session ID를 확인하고 정상적으로 인증된 사용자의 요청이라고 판단**
6. 사용자가 의도하지 않은 데이터 변경 작업이 수행

<br>

### CSRF Token

**CSRF Token**은 **서버가 HTTP 요청의 위조 여부를 검증하기 위해 사용**하는 예측하기 어려운 보안 토큰

Session ID만으로는 해당 요청이 정상적인 웹사이트에서 발생한 요청인지, 외부 웹사이트에서 유도한 요청인지 충분히 구분하기 어려움

따라서 서버는 인증 정보뿐만 아니라 CSRF Token도 함께 검증

|구분|역할|
|---|---|
|Session ID|어떤 사용자의 요청인지 식별|
|CSRF Token|외부 사이트에서 위조한 요청인지 검증하는 데 사용|

![CSRF Token 활용도](./images/29_CSRF%20Token%20역할.png)

**브라우저의 동일 출처 정책(Same-Origin Policy)**으로 인해 일반적으로 **악성 웹사이트는 정상 웹사이트의 HTML 이나 Cookie에 저장된 CSRF 정보 직접 읽기 불가**

<br>

### csrf_token Template Tag

Django에서 POST 요청을 전송하는 HTML Form에는 일반적으로 `csrf_token` Tag 작성

```HTML
<form action="{% url 'articles:create' %}" method="POST">
  {% csrf_token %}

  <div>
      <label for="title">제목 :</label>
      <input type="text" name="title" id="title">
  </div>

  <div>
      <label for="content">내용 :</label>
      <textarea name="content" id="content"></textarea>
  </div>

  <input type="submit" value="작성">
</form>
```

`{% csrf_token %}` 은 Django Template이 렌더링 되는 과정에서 다음과 같은 HTML 태그로 변환됨

```HTML
<input type="hidden"
       name="csrfmiddlewaretoken"
       value="생성된_CSRF_Token">
```

|속성|설명|
|---|---|
|`type="hidden"`|브라우저 화면에 표시되지 않는 입력 요소|
|`name="csrfmiddlewaretoken"`|서버에 전달되는 데이터의 Key|
|`value`|서버가 제공한 CSRF Token|

<br>
<hr>
<br>

## 9. Redirect

`redirect()` 는 Django에서 제공하는 Shortcut 함수 중 하나로, **클라이언트가 특정 URL로 새로운 HTTP 요청을 전송하도록 유도**하는 HTTP 응답을 생성하는 함수

일반적으로 서버에서 데이터 생성, 수정, 삭제 등의 작업을 완료한 후 **클라이언트를 다른 페이지로 이동시키기 위해 사용**

`redirect()` 는 서버에서 다른 View 함수를 직접 호출하는 것이 아닌, 클라이언트에게 새로운 URL로 다시 요청을 전송하도록 응답하는 함수

<br>

### `redirect()` 동작 과정

```python
def create(request):
  title = request.POST.get('title')
  content = request.POST.get('content')

  article = Article(title=title, content=content)
  article.save()

  return redirect('articles:index')
```
[Redirect 동작 흐름](./images/30_redirect%20동작%20흐름.png)

1. 클라이언트가 게시글 생성을 위해 POST 요청을 전송
2. Django의 URL Routing을 통해 `create()` View 함수가 호출되고 DB에 게시글 저장
3. `redirect()` 를 통해 `302 Found` 상태 코드와 **이동할 URL이 포함된 HTTP 응답을 반환**
4. 클라이언트는 응답의 `Location` 헤더를 확인하여 **해당 URL로 새로운 GET 요청을 전송**
5. Django는 다시 URL Routing을 수행하고 `index()` View 함수를 호출
6. `index()` 에서 전체 게시글을 조회하고 Template을 렌더링하여 클라이언트에게 응답

즉, **위의 과정에서는 두 번읜 HTTP 요청과 두 번의 HTTP 응답이 발생**

<br>

### `render()`과 `redirect()` 차이

![render & redirect](./images/31_render%20vs%20redirect.png)

|구분|`render()`|`redirect()`|
|---|---|---|
|사용 목적|Template 렌더링|다른 URL로 요청 유도|
|반환 객체|`HttpResponse`|`HttpResponseRedirect` (기본값)|
|기본 상태 코드|200 OK|302 Found|
|브라우저 URL|유지|대상 URL로 변경|
|새로운 HTTP 요청|발생하지 않음|발생함|
|URL Routing 재수행|X|O|
|Content 전달|가능|직접 전달 불가능|
|주요 사용 시점|페이지 조회, 폼 표시|데이터 변경 완료 이후|

<br>

### POST 요청 이후 `redirect()` 사용하는 이유

POST 요청을 통해 DB에 데이터를 생성한 이후 `render()` 사용하면 브라우저의 새로고침으로 인해 동일한 POST 요청이 다시 전송될 수 있음

**1. render()`를 사용하는 경우 -- 바람직하지 못한 방법**

```python
def create(request):
  title = request.POST.get('title')
  content = request.POST.get('content')

  article = Article(title=title, content=content)
  article.save()

  articles = Article.objects.all()

  context = {
    'articles': articles
  }

  return render(request, 'articles/index.html', context)
```

- 전체 게시글 조회 화면이 표시되지만 브라우저의 URL은 `/artlces/create/`로 유지된다. 이 상태에서 새로고침하면 브라우저가 Form을 재제출을 요청할 수 있으며, 사용자가 이를 승인하면 동일한 게시글이 중복 생성될 수 있다.

**2. `redirect()` -- 권장 방식**

```python
def create(request):
  title = request.POST.get('title')
  content = request.POST.get('content')

  article = Article(title=title, content=content)
  article.save()

  return redirect('articles:index')
```

- POST 요청을 처리한 이후 새로운 GET 요청을 전송하도록 유도. 따라서 이동한 페이지에서 새로고침하더라도 전체 게시글을 조회하는 GET 요청만 다시 발생

<br>

### PRG(Post-Redirect-Get) 패턴

POST 요청을 처리한 이후 redirect 응답을 반환하여 클라이언트가 새로운 GET 요청을 전송하도록 유도하는 웹 개발 패턴

![PRG (Post-Redirect-Get)](./images/32_PRG%20패턴.png)

<br>
<hr>
<br>

## 10. Cache (캐시)

**Cache**는 데이터를 다시 요청하거나 연산할 때 발생하는 시간과 비용을 줄이기 위해, **이전에 조회하거나 처리한 데이터를 임시로 저장하는 저장 공간 또는 기술**

**동일한 데이터가 필요한 경우** 원본 데이터에 다시 접근하거나 동일한 연산을 반복하지 않고, **Cache에 저장된 데이터를 재사용**한다.

이러한 방식으로 데이터를 저장하고 재사용하는 행위를 Caching(캐싱) 이라고 한다.

|용어|의미|
|---|---|
|Cache|데이터를 임시로 저장하는 공간 또는 저장된 데이터|
|Caching|데이터를 Cache에 저장하고 재사용하는 기술|
|Cache Data|Cache에 저장된 데이터|

<br>

### Cache를 사용하는 이유

동일한 게시글 조회 요청이 100번 발생하면 별도의 캐싱이 없는 경우 Database 조회 작업도 100번 수행될 수 있음

사용자가 증가할수록 서버와 Database의 부담이 증가하게 된다

**Cache를 사용하는 경우**
![Cache 사용성](./images/33_Cache%20사용성.png)

최초 요청에서는 Database에 접근하여 데이터를 조회하고, 조회한 결과를 Cache에 저장

이후 동일한 데이터에 대한 요청이 발생하면 Database에 접근하지 않고 Cache에 저장된 데이터 반환가능

- 데이터 조회 및 응답 시간 단축
- 서버의 연산 부담 감소
- Database 접근 횟수 감소
- 네트워크 사용량 감소 (캐시의 위치에 따라)
- 동시에 처리할 수 있는 요청 수 증가

<br>

### Cache의 주요 개념

**1. Cache Hit (캐시 적중)**

요청한 데이터가 Cache에 존재하고 재사용할 수 있는 상태인 경우를 의미

원본 데이터에 다시 접근하지 않고 Cache에 저장된 데이터를 사용

<br>

**2. Cache Miss (캐시 미스)**

요청한 데이터가 Cache에 존재하지 않거나 재사용할 수 없는 경우 의미

원본 데이터에 접근하여 데이터를 가져오고, 필요한 경우 해당 데이터를 Cache에 저장

<br>

**3. Cache Hit Ratio (캐시 적중률)**

전체 Cache 조회 횟수 중 Cache Hit가 발생한 비율 의미

<br>

**4. TTL (Time To Live)**

Cache에 저장된 데이터가 유효한 상태로 유지되는 시간 의미

<br>

**5. Cache Invalidation (캐시 무효화)**

Cache에 저장된 데이터가 더 이상 유효하지 않을 때 해당 데이터를 삭제하거나 사용할 수 없도록 처리하는 작업

예를 들어 사용자가 게시글을 수정하면 Database의 게시글 내용은 변경되지만 Cache에는 수정 이전의 데이터가 남아 있을 수 있다.

이러한 문제를 방지하기 위해 기존 Cache를 무효화하거나 갱신하는 작업 필요

<br>

### Cache 종류

|종류|저장 대상|주요 목적|
|---|---|---|
|CPU Cache|명령어, 데이터|CPU의 메모리 접근 시간 단축|
|Brower Cache|이미지, CSS, JS, HTTP 응답|서버 요청 및 다운로드 감소|
|CDN Cache|정적 리소스, HTTP 응답|원본 서버 접근 및 전송 지연 감소|
|Application Cache|DB 조회 결과, 연산 결과|서버의 연산 및 DB 접근 감소|
|Database Cache|데이터 페이지, 인덱스 등|디스크 접근 감소|

<br>

### Brower Cache (브라우저 캐시)

Brower Cache는 **브라우저가 서버로부터 전달받은 HTTP 응답을 저장**하고, 이후 동일한 리소스가 필요한 경우 이를 **재사용**하는 기술

**HTTP Cache 관련 Header**

서버는 HTTP Response Header를 통해 브라우저에 캐시 정책을 전달 가능

```http
HTTP/1.1 200 OK
Content-Type: text/css
Cache-Control: max-age=3600
```

|Header 및 지시어|설명|
|---|---|
|`Cache-Control: max-age`|캐시의 유효 기간 지정|
|`Cache-Control: no-cache`|재사용하기 전에 서버에 유효성 검증 필요|
|`Cache-Control: no-store`|응답을 Cache에 저장하지 않도록 지시|
|`Cache-Control: private`|공유 Cache에는 저장하지 않도록 지시|
|`Expires`|응답의 만료 시점 지정|
|`ETag`|리소스의 버전을 식별하는 값|
|`Last-Modified`|리소스가 마지막으로 수정된 시점|

<br>

### Application Cache (애플리케이션 캐시)

Application Cache는 **애플리케이션 서버에서 데이터 조회 결과나 연산 결과 등을 저장하고 재사용**하는 기술

Brower Cache와 달리 클라이언트가 서버에 HTTP 요청을 전송하더라도, 서버 내부에서 Cache를 활용하여 Database 접근이나 연산을 생략할 수 있다.

[Application Cache 예시](./images/34_Application%20Cache%20예시.png)

<br>

### Django의 Cache FrameWork

Django는 애플리케이션에서 캐싱을 사용할 수 있도록 자체적으로 Cache Framework 제공

**1. Cache 설정**

```python
# settings.py 
CACHES = {
  'default': {
    'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    'LOCATION': 'articles-cache',
    'TIMEOUT': 60,
  }
}
```

|설정|설명|
|---|---|
|`default`|기본적으로 사용할 Cache 설정의 이름|
|`BACKEND`|Cache 데이터를 저장하고 관리하는 방식|
|`LOCATION`|Cache 저장소를 식별하기 위한 값|
|`TIMEOUT`|기본 Cache 유효 기간 (초 단위)|

- 위 설정은 별도의 Redis 설치 없이 애플리케이션 프로세스의 메모리의 Cache 저장소로 사용하는 예시

<br>

**2. Cache API**

Django는 Cache 데이터를 생성, 조회, 삭제할 수 있는 API를 제공

```python
from django.core.cache import cache
```

|메서드|설명|
|---|---|
|`cache.set(key, value, timeout)`|Cache에 데이터 저장|
|`cache.get(key)`|Cache에 저장된 데이터 조회|
|`cache.delete(key)`|특정 Cache 데이터 삭제|
|`cache.clear()`|해당 Cache 저장소의 모든 데이터 삭제|
|`cache.add(key.value)`|해당 Key가 존재하지 않은 경우에만 저장|
|`cache.get_or_set(key, default)`|데이터가 없으면 기본값으로 저장하고 반환|

- Cache는 일반적으로 Key-Value 형태로 데이터를 관리

```python
# Cache에 데이터 저장 (60초 동안 유지)
cache.set('username', 'django', timeout=60)

# Cache에 저장된 데이터 조회
username = cache.get('username')

print(username) # django

# Cache 데이터 삭제
cache.delete('username')

print(cache.get('username')) # None
```

<br>

### Cache의 장단점

|구분|내용|
|---|---|
|장점|데이터 조회 속도 향상|
|장점|Database 접근 횟수 감소|
|장점|서버의 연산 부담 감소|
|장점|서버의 처리량 향상|
|단점|원본 데이터와의 정합성 문제|
|단점|추가적인 메모리 및 저장 공간 필요|
|단점|Cache 만료 및 무효화 관리 필요|
|단점|시스템 구조와 관리 복잡도 증가|
