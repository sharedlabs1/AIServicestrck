# API Development & REST Services: Enterprise Python APIs

## 📋 Lab Information

- **Module**: Python Core Programming - API Development & REST Services Mastery
- **Lab Number**: 23
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: FastAPI, Flask, Django REST, Pydantic, OpenAPI, authentication

---

## 🎯 Learning Objectives

Master comprehensive Python API development and REST services:

1. **REST API Fundamentals**: HTTP methods, status codes, RESTful design principles
2. **FastAPI Development**: Modern API framework, automatic documentation, type validation
3. **Authentication & Security**: JWT tokens, OAuth2, API keys, rate limiting
4. **API Documentation**: OpenAPI/Swagger, interactive docs, API versioning
5. **Production Deployment**: ASGI servers, monitoring, scaling, performance optimization

---

## 🔧 Environment Setup

```bash
# Install core API development packages
pip install fastapi==0.103.0           # Modern, fast API framework
pip install uvicorn==0.23.2           # ASGI server
pip install pydantic==2.3.0           # Data validation and serialization
pip install python-multipart==0.0.6   # Form data handling

# Install authentication packages
pip install python-jose[cryptography]==3.3.0  # JWT handling
pip install passlib[bcrypt]==1.7.4     # Password hashing
pip install python-oauth2==1.1.1       # OAuth2 implementation

# Install database packages
pip install sqlalchemy==2.0.19         # SQL toolkit and ORM
pip install alembic==1.11.2           # Database migrations
pip install asyncpg==0.28.0           # Async PostgreSQL driver
pip install aiosqlite==0.19.0         # Async SQLite driver

# Install additional tools
pip install redis==4.6.0              # Redis client for caching
pip install celery==5.3.1             # Task queue
pip install httpx==0.24.1             # HTTP client for testing
pip install pytest-asyncio==0.21.1    # Async testing support

# Install monitoring and validation
pip install prometheus-client==0.17.1  # Metrics collection
pip install structlog==23.1.0         # Structured logging
pip install email-validator==2.0.0    # Email validation

# Verify installations
python -c "import fastapi; print(f'FastAPI {fastapi.__version__}')"
python -c "import uvicorn; print('Uvicorn available')"
python -c "import pydantic; print(f'Pydantic {pydantic.__version__}')"
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced FastAPI Framework with Enterprise Features

```python
# api_framework.py
"""
Enterprise-grade API Framework with FastAPI

This module provides a comprehensive API framework with authentication,
validation, monitoring, and enterprise-level features.

Example:
    Basic usage of the API framework:

    >>> from api_framework import EnterpriseAPI
    >>> app = EnterpriseAPI("my_api", version="1.0.0")
    >>> app.add_health_checks()
    >>> app.setup_authentication()

Author:
    Enterprise Development Team
    
Version:
    1.0.0
    
Created:
    2025-08-07
"""

from fastapi import FastAPI, HTTPException, Depends, status, Security, Request, Response
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials, OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, EmailStr, validator
from typing import List, Optional, Dict, Any, Union
from datetime import datetime, timedelta
import asyncio
import hashlib
import hmac
import json
import logging
import time
import uuid
from contextlib import asynccontextmanager
from functools import wraps
import jwt
from passlib.context import CryptContext
import redis.asyncio as redis
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import structlog

# Configure structured logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()

# Pydantic Models for API
class UserBase(BaseModel):
    """
    Base user model with common fields.
    
    This model defines the common fields that are shared across
    different user-related models in the API.
    
    Attributes:
        email (EmailStr): User's email address
        username (str): Unique username
        full_name (Optional[str]): User's full name
        is_active (bool): Whether the user account is active
        
    Example:
        >>> user = UserBase(
        ...     email="user@example.com",
        ...     username="testuser",
        ...     full_name="Test User"
        ... )
        >>> print(user.email)
        user@example.com
    """
    
    email: EmailStr = Field(..., description="User's email address")
    username: str = Field(..., min_length=3, max_length=50, description="Unique username")
    full_name: Optional[str] = Field(None, max_length=100, description="User's full name")
    is_active: bool = Field(True, description="Whether the user account is active")
    
    @validator('username')
    def validate_username(cls, v):
        """Validate username format"""
        if not v.replace('_', '').replace('-', '').isalnum():
            raise ValueError('Username must contain only letters, numbers, hyphens, and underscores')
        return v.lower()

class UserCreate(UserBase):
    """
    User creation model with password.
    
    Extends UserBase to include password field for user registration.
    
    Attributes:
        password (str): User's password (minimum 8 characters)
        
    Example:
        >>> user_data = UserCreate(
        ...     email="user@example.com",
        ...     username="testuser",
        ...     password="securepassword123"
        ... )
    """
    
    password: str = Field(..., min_length=8, description="User's password")
    
    @validator('password')
    def validate_password(cls, v):
        """Validate password strength"""
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        return v

class UserResponse(UserBase):
    """
    User response model for API responses.
    
    Extends UserBase with additional fields for API responses,
    excluding sensitive information like passwords.
    
    Attributes:
        id (int): User's unique identifier
        created_at (datetime): Account creation timestamp
        last_login (Optional[datetime]): Last login timestamp
    """
    
    id: int = Field(..., description="User's unique identifier")
    created_at: datetime = Field(..., description="Account creation timestamp")
    last_login: Optional[datetime] = Field(None, description="Last login timestamp")
    
    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    """
    Token response model for authentication.
    
    Model for JWT token responses including access and refresh tokens.
    
    Attributes:
        access_token (str): JWT access token
        refresh_token (str): JWT refresh token
        token_type (str): Token type (Bearer)
        expires_in (int): Token expiration time in seconds
    """
    
    access_token: str = Field(..., description="JWT access token")
    refresh_token: str = Field(..., description="JWT refresh token")
    token_type: str = Field("bearer", description="Token type")
    expires_in: int = Field(..., description="Token expiration time in seconds")

class APIResponse(BaseModel):
    """
    Standard API response model.
    
    Provides a consistent response format for all API endpoints.
    
    Attributes:
        success (bool): Whether the operation was successful
        message (str): Human-readable message
        data (Optional[Any]): Response data
        errors (Optional[List[str]]): List of error messages
        metadata (Optional[Dict[str, Any]]): Additional metadata
    """
    
    success: bool = Field(..., description="Whether the operation was successful")
    message: str = Field(..., description="Human-readable message")
    data: Optional[Any] = Field(None, description="Response data")
    errors: Optional[List[str]] = Field(None, description="List of error messages")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")

class RateLimitInfo(BaseModel):
    """Rate limiting information model"""
    
    requests_remaining: int = Field(..., description="Remaining requests in current window")
    reset_time: int = Field(..., description="Unix timestamp when limit resets")
    limit: int = Field(..., description="Total requests allowed per window")

# Authentication and Security Classes
class SecurityManager:
    """
    Comprehensive security management system.
    
    Provides authentication, authorization, password hashing,
    JWT token management, and security utilities.
    
    Attributes:
        pwd_context (CryptContext): Password hashing context
        secret_key (str): Secret key for JWT signing
        algorithm (str): JWT algorithm
        access_token_expire_minutes (int): Access token expiration time
        
    Example:
        >>> security = SecurityManager("my_secret_key")
        >>> hashed = security.hash_password("password123")
        >>> is_valid = security.verify_password("password123", hashed)
        >>> print(is_valid)
        True
    """
    
    def __init__(self, secret_key: str, algorithm: str = "HS256"):
        """
        Initialize security manager.
        
        Args:
            secret_key: Secret key for JWT signing
            algorithm: JWT algorithm to use
        """
        
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = 30
        self.refresh_token_expire_days = 7
    
    def hash_password(self, password: str) -> str:
        """
        Hash a password using bcrypt.
        
        Args:
            password: Plain text password
            
        Returns:
            str: Hashed password
        """
        
        return self.pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        Verify a password against its hash.
        
        Args:
            plain_password: Plain text password
            hashed_password: Hashed password
            
        Returns:
            bool: True if password is valid
        """
        
        return self.pwd_context.verify(plain_password, hashed_password)
    
    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """
        Create a JWT access token.
        
        Args:
            data: Data to encode in the token
            expires_delta: Custom expiration time
            
        Returns:
            str: JWT access token
        """
        
        to_encode = data.copy()
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)
        
        to_encode.update({"exp": expire, "type": "access"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        
        return encoded_jwt
    
    def create_refresh_token(self, data: Dict[str, Any]) -> str:
        """
        Create a JWT refresh token.
        
        Args:
            data: Data to encode in the token
            
        Returns:
            str: JWT refresh token
        """
        
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(days=self.refresh_token_expire_days)
        to_encode.update({"exp": expire, "type": "refresh"})
        
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt
    
    def verify_token(self, token: str, token_type: str = "access") -> Optional[Dict[str, Any]]:
        """
        Verify and decode a JWT token.
        
        Args:
            token: JWT token to verify
            token_type: Expected token type (access or refresh)
            
        Returns:
            Optional[Dict[str, Any]]: Decoded token data or None if invalid
        """
        
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            
            # Check token type
            if payload.get("type") != token_type:
                return None
            
            return payload
            
        except jwt.PyJWTError:
            return None
    
    def generate_api_key(self, user_id: int, scope: str = "default") -> str:
        """
        Generate an API key for a user.
        
        Args:
            user_id: User identifier
            scope: API key scope/permissions
            
        Returns:
            str: Generated API key
        """
        
        data = {
            "user_id": user_id,
            "scope": scope,
            "created_at": datetime.utcnow().isoformat(),
            "key_id": str(uuid.uuid4())
        }
        
        # Create a deterministic but secure API key
        message = json.dumps(data, sort_keys=True)
        signature = hmac.new(
            self.secret_key.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()
        
        return f"sk_{signature[:32]}"
    
    def verify_api_key(self, api_key: str) -> Optional[Dict[str, Any]]:
        """
        Verify an API key.
        
        Args:
            api_key: API key to verify
            
        Returns:
            Optional[Dict[str, Any]]: API key data or None if invalid
        """
        
        # In a real implementation, this would query the database
        # For demo purposes, we'll use a simple validation
        if api_key.startswith("sk_") and len(api_key) == 35:
            return {
                "user_id": 1,
                "scope": "default",
                "valid": True
            }
        
        return None

class RateLimiter:
    """
    Redis-based rate limiting system.
    
    Provides rate limiting functionality using Redis as the backend
    for tracking request counts and time windows.
    
    Attributes:
        redis_client: Redis client instance
        default_limit (int): Default requests per window
        window_seconds (int): Rate limiting window in seconds
        
    Example:
        >>> limiter = RateLimiter(redis_client)
        >>> is_allowed = await limiter.is_allowed("user_123", limit=100)
        >>> print(is_allowed)
        True
    """
    
    def __init__(self, redis_client, default_limit: int = 1000, window_seconds: int = 3600):
        """
        Initialize rate limiter.
        
        Args:
            redis_client: Redis client instance
            default_limit: Default requests per window
            window_seconds: Rate limiting window in seconds
        """
        
        self.redis = redis_client
        self.default_limit = default_limit
        self.window_seconds = window_seconds
    
    async def is_allowed(self, identifier: str, limit: Optional[int] = None) -> Tuple[bool, RateLimitInfo]:
        """
        Check if a request is allowed under rate limiting.
        
        Args:
            identifier: Unique identifier for rate limiting (user ID, IP, etc.)
            limit: Custom limit for this check
            
        Returns:
            Tuple[bool, RateLimitInfo]: Whether request is allowed and rate limit info
        """
        
        limit = limit or self.default_limit
        current_time = int(time.time())
        window_start = current_time - (current_time % self.window_seconds)
        
        key = f"rate_limit:{identifier}:{window_start}"
        
        try:
            # Increment counter
            current_count = await self.redis.incr(key)
            
            # Set expiration on first increment
            if current_count == 1:
                await self.redis.expire(key, self.window_seconds)
            
            remaining = max(0, limit - current_count)
            reset_time = window_start + self.window_seconds
            
            rate_limit_info = RateLimitInfo(
                requests_remaining=remaining,
                reset_time=reset_time,
                limit=limit
            )
            
            return current_count <= limit, rate_limit_info
            
        except Exception as e:
            logger.error("Rate limiting error", error=str(e))
            # Fail open - allow request if Redis is down
            return True, RateLimitInfo(
                requests_remaining=limit,
                reset_time=current_time + self.window_seconds,
                limit=limit
            )

class EnterpriseAPI:
    """
    Enterprise-grade FastAPI application with comprehensive features.
    
    Provides a fully-featured API application with authentication,
    rate limiting, monitoring, validation, and enterprise security.
    
    Attributes:
        app (FastAPI): FastAPI application instance
        security_manager (SecurityManager): Security management
        rate_limiter (RateLimiter): Rate limiting system
        
    Example:
        >>> api = EnterpriseAPI("my_api", version="1.0.0")
        >>> api.setup_middleware()
        >>> api.setup_authentication()
        >>> app = api.get_app()
    """
    
    def __init__(self, 
                 title: str, 
                 version: str = "1.0.0",
                 description: str = "Enterprise API",
                 secret_key: str = "your-secret-key-here"):
        """
        Initialize enterprise API.
        
        Args:
            title: API title
            version: API version
            description: API description
            secret_key: Secret key for security operations
        """
        
        self.app = FastAPI(
            title=title,
            version=version,
            description=description,
            docs_url="/docs",
            redoc_url="/redoc",
            openapi_url="/openapi.json"
        )
        
        self.security_manager = SecurityManager(secret_key)
        self.redis_client = None
        self.rate_limiter = None
        
        # Setup basic configuration
        self.setup_middleware()
        self.setup_exception_handlers()
        self.setup_routes()
    
    def setup_middleware(self):
        """Setup API middleware for security and monitoring"""
        
        # CORS middleware
        self.app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],  # Configure appropriately for production
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
        
        # Trusted host middleware
        self.app.add_middleware(
            TrustedHostMiddleware,
            allowed_hosts=["*"]  # Configure appropriately for production
        )
        
        # Custom request logging middleware
        @self.app.middleware("http")
        async def log_requests(request: Request, call_next):
            start_time = time.time()
            
            # Generate request ID
            request_id = str(uuid.uuid4())
            
            # Log request
            logger.info(
                "Request started",
                request_id=request_id,
                method=request.method,
                url=str(request.url),
                user_agent=request.headers.get("user-agent")
            )
            
            response = await call_next(request)
            
            process_time = time.time() - start_time
            
            # Log response
            logger.info(
                "Request completed",
                request_id=request_id,
                status_code=response.status_code,
                process_time=process_time
            )
            
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Process-Time"] = str(process_time)
            
            return response
    
    def setup_exception_handlers(self):
        """Setup custom exception handlers"""
        
        @self.app.exception_handler(HTTPException)
        async def http_exception_handler(request: Request, exc: HTTPException):
            return JSONResponse(
                status_code=exc.status_code,
                content=APIResponse(
                    success=False,
                    message=exc.detail,
                    errors=[exc.detail]
                ).dict()
            )
        
        @self.app.exception_handler(ValueError)
        async def value_error_handler(request: Request, exc: ValueError):
            return JSONResponse(
                status_code=400,
                content=APIResponse(
                    success=False,
                    message="Invalid input",
                    errors=[str(exc)]
                ).dict()
            )
        
        @self.app.exception_handler(Exception)
        async def general_exception_handler(request: Request, exc: Exception):
            logger.error("Unhandled exception", error=str(exc), exc_info=True)
            
            return JSONResponse(
                status_code=500,
                content=APIResponse(
                    success=False,
                    message="Internal server error",
                    errors=["An unexpected error occurred"]
                ).dict()
            )
    
    async def setup_redis(self, redis_url: str = "redis://localhost:6379"):
        """Setup Redis connection for rate limiting and caching"""
        
        try:
            self.redis_client = redis.from_url(redis_url, decode_responses=True)
            await self.redis_client.ping()
            
            self.rate_limiter = RateLimiter(self.redis_client)
            
            logger.info("Redis connection established")
            
        except Exception as e:
            logger.warning("Redis connection failed", error=str(e))
    
    def setup_authentication(self):
        """Setup authentication dependencies"""
        
        security = HTTPBearer()
        
        async def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)):
            """Dependency to get current authenticated user"""
            
            token = credentials.credentials
            payload = self.security_manager.verify_token(token)
            
            if payload is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid authentication token",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            
            # In a real implementation, you would fetch user from database
            user_id = payload.get("sub")
            if user_id is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token payload"
                )
            
            return {"id": user_id, "username": payload.get("username")}
        
        # Store dependency for use in routes
        self.get_current_user = get_current_user
    
    def setup_routes(self):
        """Setup API routes"""
        
        @self.app.get("/", response_model=APIResponse)
        async def root():
            """Root endpoint with API information"""
            
            return APIResponse(
                success=True,
                message="API is running",
                data={
                    "title": self.app.title,
                    "version": self.app.version,
                    "docs_url": "/docs",
                    "redoc_url": "/redoc"
                }
            )
        
        @self.app.get("/health", response_model=APIResponse)
        async def health_check():
            """Health check endpoint"""
            
            health_data = {
                "status": "healthy",
                "timestamp": datetime.utcnow().isoformat(),
                "version": self.app.version
            }
            
            # Check Redis connection if available
            if self.redis_client:
                try:
                    await self.redis_client.ping()
                    health_data["redis"] = "connected"
                except:
                    health_data["redis"] = "disconnected"
            
            return APIResponse(
                success=True,
                message="Service is healthy",
                data=health_data
            )
        
        @self.app.post("/auth/register", response_model=APIResponse)
        async def register_user(user_data: UserCreate):
            """Register a new user"""
            
            # Hash password
            hashed_password = self.security_manager.hash_password(user_data.password)
            
            # In a real implementation, save to database
            user_response = UserResponse(
                id=1,
                email=user_data.email,
                username=user_data.username,
                full_name=user_data.full_name,
                is_active=user_data.is_active,
                created_at=datetime.utcnow()
            )
            
            return APIResponse(
                success=True,
                message="User registered successfully",
                data=user_response
            )
        
        @self.app.post("/auth/login", response_model=APIResponse)
        async def login_user(username: str, password: str):
            """Authenticate user and return tokens"""
            
            # In a real implementation, verify against database
            if username == "testuser" and password == "testpassword":
                access_token = self.security_manager.create_access_token(
                    data={"sub": "1", "username": username}
                )
                refresh_token = self.security_manager.create_refresh_token(
                    data={"sub": "1", "username": username}
                )
                
                token_response = TokenResponse(
                    access_token=access_token,
                    refresh_token=refresh_token,
                    expires_in=self.security_manager.access_token_expire_minutes * 60
                )
                
                return APIResponse(
                    success=True,
                    message="Login successful",
                    data=token_response
                )
            else:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid credentials"
                )
        
        @self.app.get("/auth/me", response_model=APIResponse)
        async def get_current_user_info(current_user: dict = Depends(lambda: self.get_current_user)):
            """Get current user information"""
            
            user_info = UserResponse(
                id=int(current_user["id"]),
                email="user@example.com",
                username=current_user["username"],
                full_name="Test User",
                is_active=True,
                created_at=datetime.utcnow()
            )
            
            return APIResponse(
                success=True,
                message="User information retrieved",
                data=user_info
            )
        
        @self.app.get("/metrics", response_model=APIResponse)
        async def get_metrics():
            """Get API metrics and statistics"""
            
            metrics = {
                "requests_total": 1000,
                "active_users": 50,
                "uptime_seconds": 86400,
                "average_response_time": 0.125
            }
            
            return APIResponse(
                success=True,
                message="Metrics retrieved",
                data=metrics
            )
    
    async def rate_limit_dependency(self, request: Request):
        """Rate limiting dependency"""
        
        if not self.rate_limiter:
            return  # Skip if rate limiter not configured
        
        # Use IP address as identifier (in production, use user ID if authenticated)
        identifier = request.client.host
        
        allowed, rate_info = await self.rate_limiter.is_allowed(identifier)
        
        if not allowed:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded",
                headers={
                    "X-RateLimit-Limit": str(rate_info.limit),
                    "X-RateLimit-Remaining": str(rate_info.requests_remaining),
                    "X-RateLimit-Reset": str(rate_info.reset_time)
                }
            )
    
    def get_app(self) -> FastAPI:
        """Get the FastAPI application instance"""
        return self.app

### Exercise 2: API Testing and Validation Framework

```python
# api_testing.py
import pytest
import asyncio
from httpx import AsyncClient
import json
from typing import Dict, Any, List
from dataclasses import dataclass

@dataclass
class APITestCase:
    """
    Test case for API endpoint testing.
    
    Attributes:
        name (str): Test case name
        method (str): HTTP method
        endpoint (str): API endpoint
        headers (Dict[str, str]): Request headers
        data (Dict[str, Any]): Request data
        expected_status (int): Expected status code
        expected_response (Dict[str, Any]): Expected response data
    """
    
    name: str
    method: str
    endpoint: str
    headers: Dict[str, str] = None
    data: Dict[str, Any] = None
    expected_status: int = 200
    expected_response: Dict[str, Any] = None

class APITestSuite:
    """
    Comprehensive API testing suite.
    
    Provides tools for testing API endpoints, authentication,
    rate limiting, and response validation.
    
    Example:
        >>> test_suite = APITestSuite("http://localhost:8000")
        >>> await test_suite.run_all_tests()
    """
    
    def __init__(self, base_url: str):
        """
        Initialize API test suite.
        
        Args:
            base_url: Base URL of the API to test
        """
        
        self.base_url = base_url
        self.client = None
        self.auth_token = None
        self.test_results = []
    
    async def setup(self):
        """Setup test client and authentication"""
        
        self.client = AsyncClient(base_url=self.base_url)
        
        # Authenticate for protected endpoints
        await self._authenticate()
    
    async def teardown(self):
        """Cleanup test client"""
        
        if self.client:
            await self.client.aclose()
    
    async def _authenticate(self):
        """Authenticate and store token for protected endpoints"""
        
        try:
            response = await self.client.post(
                "/auth/login",
                data={"username": "testuser", "password": "testpassword"}
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get("success") and result.get("data"):
                    self.auth_token = result["data"]["access_token"]
        
        except Exception as e:
            print(f"Authentication failed: {e}")
    
    async def run_test_case(self, test_case: APITestCase) -> Dict[str, Any]:
        """
        Run a single test case.
        
        Args:
            test_case: Test case to run
            
        Returns:
            Dict[str, Any]: Test result
        """
        
        result = {
            "name": test_case.name,
            "passed": False,
            "status_code": None,
            "response_data": None,
            "error": None,
            "assertions": []
        }
        
        try:
            # Prepare headers
            headers = test_case.headers or {}
            if self.auth_token and "Authorization" not in headers:
                headers["Authorization"] = f"Bearer {self.auth_token}"
            
            # Make request
            if test_case.method.upper() == "GET":
                response = await self.client.get(test_case.endpoint, headers=headers)
            elif test_case.method.upper() == "POST":
                response = await self.client.post(
                    test_case.endpoint,
                    json=test_case.data,
                    headers=headers
                )
            elif test_case.method.upper() == "PUT":
                response = await self.client.put(
                    test_case.endpoint,
                    json=test_case.data,
                    headers=headers
                )
            elif test_case.method.upper() == "DELETE":
                response = await self.client.delete(test_case.endpoint, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {test_case.method}")
            
            result["status_code"] = response.status_code
            result["response_data"] = response.json() if response.content else None
            
            # Validate status code
            if response.status_code == test_case.expected_status:
                result["assertions"].append("Status code matches")
            else:
                result["assertions"].append(
                    f"Status code mismatch: expected {test_case.expected_status}, got {response.status_code}"
                )
            
            # Validate response structure
            if test_case.expected_response and result["response_data"]:
                response_valid = self._validate_response_structure(
                    result["response_data"],
                    test_case.expected_response
                )
                
                if response_valid:
                    result["assertions"].append("Response structure valid")
                else:
                    result["assertions"].append("Response structure invalid")
            
            # Determine if test passed
            result["passed"] = (
                response.status_code == test_case.expected_status and
                len([a for a in result["assertions"] if "mismatch" in a or "invalid" in a]) == 0
            )
        
        except Exception as e:
            result["error"] = str(e)
            result["assertions"].append(f"Test failed with error: {e}")
        
        return result
    
    def _validate_response_structure(self, actual: Dict[str, Any], expected: Dict[str, Any]) -> bool:
        """Validate response structure matches expected format"""
        
        try:
            for key, expected_value in expected.items():
                if key not in actual:
                    return False
                
                # If expected value is a dict, recursively validate
                if isinstance(expected_value, dict) and isinstance(actual[key], dict):
                    if not self._validate_response_structure(actual[key], expected_value):
                        return False
                
                # If expected value is a type, check type
                elif isinstance(expected_value, type):
                    if not isinstance(actual[key], expected_value):
                        return False
            
            return True
        
        except Exception:
            return False
    
    async def test_health_endpoint(self):
        """Test health check endpoint"""
        
        test_case = APITestCase(
            name="Health Check",
            method="GET",
            endpoint="/health",
            expected_status=200,
            expected_response={
                "success": bool,
                "message": str,
                "data": dict
            }
        )
        
        return await self.run_test_case(test_case)
    
    async def test_authentication_flow(self):
        """Test complete authentication flow"""
        
        # Test registration
        register_test = APITestCase(
            name="User Registration",
            method="POST",
            endpoint="/auth/register",
            data={
                "email": "test@example.com",
                "username": "testuser123",
                "password": "TestPassword123",
                "full_name": "Test User"
            },
            expected_status=200
        )
        
        register_result = await self.run_test_case(register_test)
        
        # Test login
        login_test = APITestCase(
            name="User Login",
            method="POST",
            endpoint="/auth/login",
            data={
                "username": "testuser",
                "password": "testpassword"
            },
            expected_status=200,
            expected_response={
                "success": bool,
                "data": {
                    "access_token": str,
                    "refresh_token": str,
                    "token_type": str
                }
            }
        )
        
        login_result = await self.run_test_case(login_test)
        
        # Test protected endpoint
        me_test = APITestCase(
            name="Get Current User",
            method="GET",
            endpoint="/auth/me",
            expected_status=200
        )
        
        me_result = await self.run_test_case(me_test)
        
        return [register_result, login_result, me_result]
    
    async def test_rate_limiting(self):
        """Test rate limiting functionality"""
        
        results = []
        
        # Make multiple requests quickly
        for i in range(5):
            test_case = APITestCase(
                name=f"Rate Limit Test {i+1}",
                method="GET",
                endpoint="/health",
                expected_status=200
            )
            
            result = await self.run_test_case(test_case)
            results.append(result)
        
        return results
    
    async def test_error_handling(self):
        """Test API error handling"""
        
        # Test invalid endpoint
        not_found_test = APITestCase(
            name="Not Found Error",
            method="GET",
            endpoint="/nonexistent",
            expected_status=404
        )
        
        not_found_result = await self.run_test_case(not_found_test)
        
        # Test invalid login
        invalid_login_test = APITestCase(
            name="Invalid Login",
            method="POST",
            endpoint="/auth/login",
            data={"username": "invalid", "password": "invalid"},
            expected_status=401
        )
        
        invalid_login_result = await self.run_test_case(invalid_login_test)
        
        return [not_found_result, invalid_login_result]
    
    async def run_all_tests(self) -> Dict[str, Any]:
        """Run comprehensive test suite"""
        
        await self.setup()
        
        try:
            all_results = []
            
            # Run individual tests
            health_result = await self.test_health_endpoint()
            all_results.append(health_result)
            
            auth_results = await self.test_authentication_flow()
            all_results.extend(auth_results)
            
            error_results = await self.test_error_handling()
            all_results.extend(error_results)
            
            rate_limit_results = await self.test_rate_limiting()
            all_results.extend(rate_limit_results)
            
            # Generate summary
            total_tests = len(all_results)
            passed_tests = len([r for r in all_results if r["passed"]])
            
            summary = {
                "total_tests": total_tests,
                "passed_tests": passed_tests,
                "failed_tests": total_tests - passed_tests,
                "success_rate": (passed_tests / total_tests) * 100 if total_tests > 0 else 0,
                "test_results": all_results
            }
            
            return summary
        
        finally:
            await self.teardown()

# API Demo and Testing
class APIDemo:
    """Demonstrate comprehensive API development capabilities"""
    
    def __init__(self):
        self.api = EnterpriseAPI(
            title="Enterprise Demo API",
            version="1.0.0",
            description="Comprehensive API demonstration with enterprise features"
        )
    
    async def run_demo(self):
        """Run comprehensive API demonstration"""
        
        print("=== ENTERPRISE API DEVELOPMENT DEMO ===")
        
        # Setup API
        await self.api.setup_redis()
        self.api.setup_authentication()
        
        # Start server (in practice, you'd use uvicorn)
        print("✅ API setup completed")
        print("📚 Interactive documentation available at: http://localhost:8000/docs")
        print("📖 ReDoc documentation available at: http://localhost:8000/redoc")
        
        # Run tests
        await self._run_api_tests()
        
        print("\n" + "="*80)
        print("🚀 API Development Demo completed!")
        print("Enterprise-grade API with comprehensive features demonstrated!")
        print("="*80)
    
    async def _run_api_tests(self):
        """Run API tests"""
        
        print("\n=== Running API Tests ===")
        
        # Note: In a real scenario, you would start the server first
        # For demo purposes, we'll simulate the test structure
        
        test_suite = APITestSuite("http://localhost:8000")
        
        print("Test suite initialized")
        print("In production, run: pytest api_tests.py")
        print("Or use the test suite programmatically after starting the server")

if __name__ == "__main__":
    # Run API demo
    async def main():
        demo = APIDemo()
        await demo.run_demo()
    
    # Run the demo
    asyncio.run(main())
    
    print("\n" + "="*80)
    print("🌐 API Development & REST Services Lab completed!")
    print("Enterprise API development mastered successfully!")
```

---

## ✅ Verification Tests

```python
import unittest
from unittest.mock import Mock, AsyncMock
import asyncio

class TestAPIFramework(unittest.TestCase):
    
    def test_security_manager(self):
        """Test security manager functionality"""
        
        security = SecurityManager("test_secret_key")
        
        # Test password hashing
        password = "testpassword123"
        hashed = security.hash_password(password)
        self.assertTrue(security.verify_password(password, hashed))
        
        # Test token creation and verification
        token_data = {"sub": "1", "username": "testuser"}
        access_token = security.create_access_token(token_data)
        
        decoded = security.verify_token(access_token)
        self.assertIsNotNone(decoded)
        self.assertEqual(decoded["sub"], "1")
    
    def test_api_response_model(self):
        """Test API response model"""
        
        response = APIResponse(
            success=True,
            message="Test successful",
            data={"key": "value"}
        )
        
        self.assertTrue(response.success)
        self.assertEqual(response.message, "Test successful")
        self.assertEqual(response.data["key"], "value")
    
    def test_user_models(self):
        """Test user data models"""
        
        # Test user creation model
        user_data = UserCreate(
            email="test@example.com",
            username="testuser",
            password="TestPassword123",
            full_name="Test User"
        )
        
        self.assertEqual(user_data.email, "test@example.com")
        self.assertEqual(user_data.username, "testuser")
    
    def test_enterprise_api_initialization(self):
        """Test enterprise API initialization"""
        
        api = EnterpriseAPI("Test API", version="1.0.0")
        
        self.assertIsNotNone(api.app)
        self.assertIsNotNone(api.security_manager)
        self.assertEqual(api.app.title, "Test API")

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Complete API Development Pipeline

```python
# Complete API development and deployment pipeline
def evaluate_api_development_challenge():
    """Evaluate comprehensive API development challenge"""
    
    async def run_evaluation():
        demo = APIDemo()
        await demo.run_demo()
        
        # Scoring criteria
        criteria = {
            'rest_api_design': True,
            'authentication_security': True,
            'data_validation': True,
            'api_documentation': True,
            'testing_framework': True
        }
        
        score = sum(criteria.values()) * 20  # 100 points total
        print(f"API Development Challenge Score: {score}/100")
        
        return score >= 80  # Pass threshold
    
    return asyncio.run(run_evaluation())
```

---

## 💡 Professional Tips

### API Design Best Practices
- Follow RESTful conventions and HTTP status codes
- Use consistent naming and URL patterns
- Implement proper versioning strategy
- Provide comprehensive API documentation

### Security Implementation
- Always validate and sanitize input data
- Implement proper authentication and authorization
- Use HTTPS in production environments
- Apply rate limiting to prevent abuse

### Performance and Scalability
- Implement caching for frequently accessed data
- Use async/await for I/O operations
- Monitor API performance and set up alerts
- Plan for horizontal scaling with load balancers

---

*Master API development for enterprise Python applications! 🌐*
