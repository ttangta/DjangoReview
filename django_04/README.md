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

실습 코드 작성을 통한 '전체 게시글 조회' 기능 구현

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

