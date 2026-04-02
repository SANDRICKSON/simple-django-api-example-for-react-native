# Django REST API for React Native - User Authentication

A production-ready Django REST API backend with JWT authentication, custom user model, and complete registration/login functionality. Perfect for React Native mobile applications.

## 📋 Overview

This project provides a complete backend API for React Native mobile applications, featuring user authentication with JWT (JSON Web Tokens), custom user model with extended fields, and comprehensive error handling.

## ✨ Features

- **Custom User Model**: Extended user model with phone number and address fields
- **JWT Authentication**: Secure token-based authentication using Simple JWT
- **User Registration**: Complete registration endpoint with validation
- **User Login**: Authentication endpoint returning JWT tokens
- **CORS Support**: Properly configured for React Native mobile apps
- **Comprehensive Logging**: Debug and error logging for development
- **Django Admin Integration**: Manage users through admin interface
- **SQLite Database**: Lightweight database for development

## 🏗️ Project Structure

```
simple-django-api-example-for-react-native/
├── manage.py                           # Django management script
├── Simple_API_for_React_Native/        # Project configuration
│   ├── __init__.py
│   ├── settings.py                     # Project settings
│   ├── urls.py                         # Main URL routing
│   ├── asgi.py                         # ASGI configuration
│   └── wsgi.py                         # WSGI configuration
└── accounts/                           # Accounts app
    ├── __init__.py
    ├── admin.py                        # Admin interface
    ├── apps.py                         # App configuration
    ├── models.py                       # Custom user model
    ├── serializers.py                  # DRF serializers
    ├── views.py                        # API views
    ├── urls.py                         # App URL routing
    ├── tests.py                        # Unit tests
    └── migrations/                     # Database migrations
        └── 0001_initial.py             # Initial migration
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip package manager
- virtualenv (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/SANDRICKSON/simple-django-api-example-for-react-native.git
   cd simple-django-api-example-for-react-native
   ```

2. **Create virtual environment**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (admin)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

## 📦 Dependencies

```txt
Django==4.2.28
djangorestframework==3.14.0
djangorestframework-simplejwt==5.3.0
django-cors-headers==4.3.0
```

## 🔧 Technical Implementation

### Custom User Model (models.py)

```python
class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=20)
    address = models.CharField(max_length=200)
    
    REQUIRED_FIELDS = ['email', 'first_name', 'phone_number', 'address']
```

**Important**: The model includes custom `groups` and `user_permissions` with unique `related_name='customuser_set'` to avoid conflicts with Django's default User model.

### Registration Serializer (serializers.py)

```python
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    
    class Meta:
        model = CustomUser
        fields = ['first_name', 'username', 'email', 'phone_number', 'address', 'password']
    
    def create(self, validated_data):
        user = CustomUser.objects.create_user(**validated_data)
        return user
```

### Login Serializer

```python
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Incorrect Credentials")
```

### API Views (views.py)

#### Registration View
```python
class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        # Returns user data and JWT tokens
        refresh = RefreshToken.for_user(user)
        return Response({
            'success': True,
            'user': {...},
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        })
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/register/` | Register new user |
| POST | `/api/login/` | Login and get tokens |

### Register Endpoint

**Request:**
```json
POST /api/register/
{
    "username": "john_doe",
    "first_name": "John",
    "email": "john@example.com",
    "phone_number": "+995599123456",
    "address": "Tbilisi, Georgia",
    "password": "securepass123"
}
```

**Response:**
```json
{
    "success": true,
    "message": "რეგისტრაცია წარმატებით დასრულდა",
    "user": {
        "id": 1,
        "username": "john_doe",
        "first_name": "John"
    },
    "tokens": {
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
        "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
    }
}
```

### Login Endpoint

**Request:**
```json
POST /api/login/
{
    "username": "john_doe",
    "password": "securepass123"
}
```

**Response:**
```json
{
    "success": true,
    "message": "წარმატებით შესვლა",
    "user": {
        "id": 1,
        "username": "john_doe",
        "first_name": "John"
    },
    "tokens": {
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
        "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
    }
}
```

## 🎨 Django Admin Interface

Access the admin panel at: `http://localhost:8000/admin/`

CustomUser model is registered and includes all fields:
- Username, password
- First name, email
- Phone number, address
- Groups and permissions

## 🔒 Security Features

### JWT Configuration (settings.py)

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'AUTH_HEADER_TYPES': ('Bearer',),
    'ALGORITHM': 'HS256',
}
```

### CORS Configuration for React Native

```python
# Allow all origins for development
CORS_ALLOW_ALL_ORIGINS = True

# Or specify allowed origins
CORS_ALLOWED_ORIGINS = [
    "http://localhost:19006",  # Expo web
    "http://localhost:8081",   # React Native Metro
    "http://10.0.2.2:8081",    # Android emulator
]

CORS_ALLOW_CREDENTIALS = True
```

## 🐛 Known Issues & Solutions

### 1. Duplicate REST Framework Settings
**Issue:** `DEFAULT_AUTHENTICATION_CLASSES` defined twice in settings.py
```python
# Remove this duplicate
'DEFAULT_AUTHENTICATION_CLASSES': [],
'UNAUTHENTICATED_USER': None,
```

**Fix:** Keep only the first definition with JWT authentication.

### 2. CSRF Middleware Disabled
**Issue:** CSRF middleware is commented out
```python
# 'django.middleware.csrf.CsrfViewMiddleware',
```

**Note:** This is acceptable for pure JSON APIs with JWT authentication, but be cautious in production.

### 3. Model Field Override
**Issue:** `first_name` field overrides AbstractUser's default
```python
first_name = models.CharField(max_length=50)  # Overrides default
```

**Fix:** Either use default field or ensure migrations handle this correctly.

## 🎯 Future Enhancements

- [ ] Add password reset functionality
- [ ] Implement email verification
- [ ] Add user profile update endpoints
- [ ] Create password change endpoint
- [ ] Add token refresh endpoint
- [ ] Implement rate limiting
- [ ] Add API documentation with Swagger/DRF-YASG
- [ ] Add unit and integration tests
- [ ] Implement social authentication (Google, Facebook)
- [ ] Add two-factor authentication (2FA)
- [ ] Create user roles and permissions system

## 📱 React Native Integration Example

```javascript
// Register user
const register = async (userData) => {
  try {
    const response = await fetch('http://your-ip:8000/api/register/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(userData),
    });
    const data = await response.json();
    
    if (data.success) {
      // Store tokens
      await AsyncStorage.setItem('accessToken', data.tokens.access);
      await AsyncStorage.setItem('refreshToken', data.tokens.refresh);
      return data.user;
    }
  } catch (error) {
    console.error('Registration error:', error);
  }
};

// Login user
const login = async (username, password) => {
  try {
    const response = await fetch('http://your-ip:8000/api/login/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username, password }),
    });
    const data = await response.json();
    
    if (data.success) {
      // Store tokens
      await AsyncStorage.setItem('accessToken', data.tokens.access);
      await AsyncStorage.setItem('refreshToken', data.tokens.refresh);
      return data.user;
    }
  } catch (error) {
    console.error('Login error:', error);
  }
};
```

## 🛠️ Development Commands

```bash
# Run development server
python manage.py runserver

# Create migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Shell plus (if installed)
python manage.py shell
```

## 🌐 Accessing from React Native (Android Emulator)

Use `10.0.2.2` instead of `localhost`:
- API URL: `http://10.0.2.2:8000/api/register/`
- Admin: `http://10.0.2.2:8000/admin/`

## 📝 Environment Variables (Recommended)

Create `.env` file for production:
```env
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=your-domain.com
DB_NAME=your_db
DB_USER=your_user
DB_PASSWORD=your_password
```

## 🤝 Contributing

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Django REST Framework team
- Simple JWT maintainers
- Django CORS headers contributors

## 🔗 Links

- **Repository**: [https://github.com/SANDRICKSON/simple-django-api-example-for-react-native.git](https://github.com/SANDRICKSON/simple-django-api-example-for-react-native.git)
- **Django Documentation**: [https://docs.djangoproject.com/](https://docs.djangoproject.com/)
- **DRF Documentation**: [https://www.django-rest-framework.org/](https://www.django-rest-framework.org/)
- **React Native**: [https://reactnative.dev/](https://reactnative.dev/)

---

⭐️ If you found this project helpful, please give it a star on GitHub!

## 📊 Testing the API with cURL

```bash
# Register user
curl -X POST http://localhost:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "first_name": "Test",
    "email": "test@example.com",
    "phone_number": "5551234567",
    "address": "Test Address",
    "password": "testpass123"
  }'

# Login
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "testpass123"}'
```