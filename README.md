# Cat Server

FastAPI 기반 웹 API 서버 (MVC 패턴)

## 프로젝트 구조

MVC (Model-View-Controller) 패턴을 따릅니다:

```
app/
├── __init__.py
├── main.py              # FastAPI 앱 인스턴스 및 라우터 등록
├── controllers/         # 컨트롤러 (MVC의 Controller)
│   ├── __init__.py
│   ├── users.py         # 사용자 컨트롤러
│   └── items.py         # 아이템 컨트롤러
├── models/              # 모델 (MVC의 Model)
│   ├── __init__.py
│   └── user.py          # 사용자 모델
├── services/            # 서비스 레이어 (선택적 - 복잡한 비즈니스 로직용)
│   ├── __init__.py
│   ├── user_service.py
│   └── item_service.py
└── core/                # 핵심 설정 및 유틸리티
    ├── __init__.py
    ├── config.py        # 애플리케이션 설정
    └── security.py      # 보안 관련 (JWT, 비밀번호 해싱)
```

## MVC 패턴 설명

### Model (모델)
- **위치**: `app/models/`
- **역할**: 데이터 구조 정의 (Pydantic 모델)
- **예시**: `User`, `Item` 등

### View (뷰)
- **위치**: FastAPI가 자동으로 JSON 응답 생성
- **역할**: API 응답 형식 (JSON)
- **설명**: FastAPI는 REST API이므로 별도의 템플릿 없이 JSON 응답

### Controller (컨트롤러)
- **위치**: `app/controllers/`
- **역할**: HTTP 요청 처리, 비즈니스 로직 호출, 응답 반환
- **예시**: `users.py`, `items.py`

## 코드 흐름

```
HTTP 요청
  ↓
Controller (controllers/)
  ↓
Service (services/) - 선택적
  ↓
Model (models/)
  ↓
JSON 응답 (View)
```

## 사용 예시

### Controller에서 Service 사용 (복잡한 로직)

```python
# app/controllers/users.py
from app.services.user_service import UserService

@router.get("/")
def get_users():
    users = UserService.get_all_users()  # 서비스 호출
    return {"users": users}
```

### Controller에서 직접 처리 (간단한 로직)

```python
# app/controllers/users.py
@router.get("/")
def get_users():
    # 간단한 경우 서비스 없이 직접 처리 가능
    return {"users": []}
```

## 설치 및 실행

### 1. 의존성 설치

```bash
uv sync
```

### 2. 서버 실행

```bash
uvicorn app.main:app --reload
```

서버가 `http://127.0.0.1:8000`에서 실행됩니다.

### 3. API 문서 확인

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API 엔드포인트

### 사용자 (Users)

- `GET /users/` - 사용자 목록 조회
- `GET /users/me` - 현재 사용자 조회
- `GET /users/{user_id}` - 특정 사용자 조회

### 아이템 (Items)

- `GET /items/` - 아이템 목록 조회
- `GET /items/{item_id}` - 특정 아이템 조회

## MVC 패턴의 장점

1. **명확한 책임 분리**: Controller, Model, Service가 각각 명확한 역할
2. **간단한 구조**: 이해하기 쉽고 유지보수 용이
3. **유연성**: 서비스 레이어는 필요할 때만 사용
4. **확장성**: 새로운 기능 추가가 쉬움
