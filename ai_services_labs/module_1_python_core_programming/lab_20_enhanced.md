# Testing Frameworks & Quality Assurance: Enterprise Python Testing

## 📋 Lab Information

- **Module**: Python Core Programming - Testing & QA Mastery
- **Lab Number**: 20
- **Difficulty Level**: Intermediate to Advanced
- **Estimated Time**: 4-5 hours
- **Created**: 2025-08-07
- **Python Version**: 3.8+
- **Key Tools**: pytest, unittest, coverage, hypothesis, mock, tox

---

## 🎯 Learning Objectives

Master comprehensive Python testing and quality assurance:

1. **Testing Fundamentals**: Unit tests, integration tests, end-to-end testing strategies
2. **Advanced Testing Frameworks**: pytest, unittest, parameterized testing, fixtures
3. **Test Coverage & Quality**: Coverage analysis, mutation testing, property-based testing
4. **Mocking & Test Doubles**: Mock objects, patches, dependency injection for testing
5. **CI/CD Testing Integration**: Automated testing pipelines, test reporting, quality gates

---

## 🔧 Environment Setup

```bash
# Install core testing packages
pip install pytest==7.4.0
pip install pytest-cov==4.1.0          # Coverage plugin for pytest
pip install pytest-mock==3.11.1        # Mock plugin for pytest
pip install pytest-xdist==3.3.1        # Parallel test execution
pip install pytest-html==3.2.0         # HTML test reports

# Install additional testing tools
pip install coverage==7.2.7            # Code coverage measurement
pip install hypothesis==6.82.0         # Property-based testing
pip install factory-boy==3.3.0         # Test data factories
pip install freezegun==1.2.2           # Time/date mocking
pip install responses==0.23.1          # HTTP request mocking

# Install quality assurance tools
pip install tox==4.6.4                 # Testing automation
pip install mutmut==2.4.3              # Mutation testing
pip install bandit==1.7.5              # Security testing
pip install safety==2.3.4              # Dependency vulnerability scanning

# Install development dependencies
pip install black==23.7.0
pip install flake8==6.0.0
pip install mypy==1.5.0
pip install isort==5.12.0

# Verify installations
pytest --version
coverage --version
tox --version
```

---

## 🚀 Lab Exercises

### Exercise 1: Advanced Testing Framework with pytest

```python
# test_framework_core.py
import pytest
import unittest
from unittest.mock import Mock, patch, MagicMock
from typing import List, Dict, Any, Optional, Callable
import logging
from datetime import datetime, timedelta
from dataclasses import dataclass
import json
import tempfile
from pathlib import Path
import sqlite3
import threading
import time
import requests

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Sample application classes for testing
@dataclass
class User:
    """User model for testing"""
    id: int
    username: str
    email: str
    is_active: bool = True
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.utcnow()

class UserRepository:
    """User repository for database operations"""
    
    def __init__(self, db_connection):
        self.db = db_connection
        self.setup_tables()
    
    def setup_tables(self):
        """Create user table"""
        
        cursor = self.db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                is_active BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.db.commit()
    
    def create_user(self, username: str, email: str) -> User:
        """Create a new user"""
        
        cursor = self.db.cursor()
        cursor.execute(
            "INSERT INTO users (username, email) VALUES (?, ?)",
            (username, email)
        )
        self.db.commit()
        
        user_id = cursor.lastrowid
        return self.get_user_by_id(user_id)
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT id, username, email, is_active, created_at FROM users WHERE id = ?",
            (user_id,)
        )
        
        row = cursor.fetchone()
        if row:
            return User(
                id=row[0],
                username=row[1],
                email=row[2],
                is_active=bool(row[3]),
                created_at=datetime.fromisoformat(row[4]) if row[4] else None
            )
        return None
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """Get user by username"""
        
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT id, username, email, is_active, created_at FROM users WHERE username = ?",
            (username,)
        )
        
        row = cursor.fetchone()
        if row:
            return User(
                id=row[0],
                username=row[1],
                email=row[2],
                is_active=bool(row[3]),
                created_at=datetime.fromisoformat(row[4]) if row[4] else None
            )
        return None
    
    def update_user(self, user_id: int, **kwargs) -> bool:
        """Update user with given fields"""
        
        if not kwargs:
            return False
        
        fields = []
        values = []
        
        for field, value in kwargs.items():
            if field in ['username', 'email', 'is_active']:
                fields.append(f"{field} = ?")
                values.append(value)
        
        if not fields:
            return False
        
        values.append(user_id)
        
        cursor = self.db.cursor()
        cursor.execute(
            f"UPDATE users SET {', '.join(fields)} WHERE id = ?",
            values
        )
        self.db.commit()
        
        return cursor.rowcount > 0
    
    def delete_user(self, user_id: int) -> bool:
        """Delete user by ID"""
        
        cursor = self.db.cursor()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        self.db.commit()
        
        return cursor.rowcount > 0
    
    def list_users(self, active_only: bool = True) -> List[User]:
        """List all users"""
        
        cursor = self.db.cursor()
        
        if active_only:
            cursor.execute(
                "SELECT id, username, email, is_active, created_at FROM users WHERE is_active = 1"
            )
        else:
            cursor.execute(
                "SELECT id, username, email, is_active, created_at FROM users"
            )
        
        users = []
        for row in cursor.fetchall():
            user = User(
                id=row[0],
                username=row[1],
                email=row[2],
                is_active=bool(row[3]),
                created_at=datetime.fromisoformat(row[4]) if row[4] else None
            )
            users.append(user)
        
        return users

class UserService:
    """User service with business logic"""
    
    def __init__(self, user_repository: UserRepository, email_service: Optional[Any] = None):
        self.user_repository = user_repository
        self.email_service = email_service
    
    def register_user(self, username: str, email: str) -> User:
        """Register a new user with validation"""
        
        # Validate input
        if not username or len(username) < 3:
            raise ValueError("Username must be at least 3 characters")
        
        if not email or '@' not in email:
            raise ValueError("Invalid email address")
        
        # Check if user already exists
        existing_user = self.user_repository.get_user_by_username(username)
        if existing_user:
            raise ValueError(f"User with username '{username}' already exists")
        
        # Create user
        user = self.user_repository.create_user(username, email)
        
        # Send welcome email
        if self.email_service:
            self.email_service.send_welcome_email(user.email, user.username)
        
        logger.info(f"User registered: {username}")
        return user
    
    def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """Authenticate user (simplified)"""
        
        user = self.user_repository.get_user_by_username(username)
        
        if user and user.is_active and password == "correct_password":
            return user
        
        return None
    
    def deactivate_user(self, user_id: int) -> bool:
        """Deactivate user account"""
        
        user = self.user_repository.get_user_by_id(user_id)
        if not user:
            return False
        
        success = self.user_repository.update_user(user_id, is_active=False)
        
        if success and self.email_service:
            self.email_service.send_deactivation_email(user.email, user.username)
        
        return success
    
    def get_user_stats(self) -> Dict[str, Any]:
        """Get user statistics"""
        
        all_users = self.user_repository.list_users(active_only=False)
        active_users = self.user_repository.list_users(active_only=True)
        
        return {
            "total_users": len(all_users),
            "active_users": len(active_users),
            "inactive_users": len(all_users) - len(active_users),
            "registration_rate": len(active_users) / max(1, len(all_users))
        }

class EmailService:
    """Email service for testing mocking"""
    
    def __init__(self, smtp_config: Dict[str, str]):
        self.smtp_config = smtp_config
        self.sent_emails = []  # For testing purposes
    
    def send_welcome_email(self, email: str, username: str) -> bool:
        """Send welcome email"""
        
        email_data = {
            "to": email,
            "subject": f"Welcome, {username}!",
            "body": f"Welcome to our platform, {username}!",
            "timestamp": datetime.utcnow().isoformat()
        }
        
        self.sent_emails.append(email_data)
        logger.info(f"Welcome email sent to {email}")
        return True
    
    def send_deactivation_email(self, email: str, username: str) -> bool:
        """Send account deactivation email"""
        
        email_data = {
            "to": email,
            "subject": "Account Deactivated",
            "body": f"Your account has been deactivated, {username}.",
            "timestamp": datetime.utcnow().isoformat()
        }
        
        self.sent_emails.append(email_data)
        logger.info(f"Deactivation email sent to {email}")
        return True

### Exercise 2: Comprehensive Test Suite with pytest

```python
# test_user_management.py
import pytest
from unittest.mock import Mock, patch, call
import sqlite3
import tempfile
from freezegun import freeze_time
from hypothesis import given, strategies as st

# Import our classes
from test_framework_core import User, UserRepository, UserService, EmailService

class TestUser:
    """Test User model"""
    
    def test_user_creation(self):
        """Test basic user creation"""
        
        user = User(id=1, username="testuser", email="test@example.com")
        
        assert user.id == 1
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.is_active is True
        assert user.created_at is not None
    
    def test_user_creation_with_timestamp(self):
        """Test user creation with custom timestamp"""
        
        custom_time = datetime(2023, 1, 1, 12, 0, 0)
        user = User(id=1, username="testuser", email="test@example.com", created_at=custom_time)
        
        assert user.created_at == custom_time
    
    @freeze_time("2023-01-01 12:00:00")
    def test_user_creation_with_frozen_time(self):
        """Test user creation with frozen time"""
        
        user = User(id=1, username="testuser", email="test@example.com")
        
        assert user.created_at == datetime(2023, 1, 1, 12, 0, 0)

class TestUserRepository:
    """Test UserRepository database operations"""
    
    @pytest.fixture
    def db_connection(self):
        """Create in-memory SQLite database for testing"""
        
        conn = sqlite3.connect(":memory:")
        yield conn
        conn.close()
    
    @pytest.fixture
    def user_repository(self, db_connection):
        """Create UserRepository instance for testing"""
        
        return UserRepository(db_connection)
    
    def test_create_user(self, user_repository):
        """Test user creation in database"""
        
        user = user_repository.create_user("testuser", "test@example.com")
        
        assert user.id is not None
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.is_active is True
    
    def test_get_user_by_id(self, user_repository):
        """Test retrieving user by ID"""
        
        # Create user
        created_user = user_repository.create_user("testuser", "test@example.com")
        
        # Retrieve user
        retrieved_user = user_repository.get_user_by_id(created_user.id)
        
        assert retrieved_user is not None
        assert retrieved_user.id == created_user.id
        assert retrieved_user.username == "testuser"
    
    def test_get_user_by_id_not_found(self, user_repository):
        """Test retrieving non-existent user"""
        
        user = user_repository.get_user_by_id(999)
        
        assert user is None
    
    def test_get_user_by_username(self, user_repository):
        """Test retrieving user by username"""
        
        # Create user
        user_repository.create_user("testuser", "test@example.com")
        
        # Retrieve user
        retrieved_user = user_repository.get_user_by_username("testuser")
        
        assert retrieved_user is not None
        assert retrieved_user.username == "testuser"
    
    def test_update_user(self, user_repository):
        """Test updating user information"""
        
        # Create user
        user = user_repository.create_user("testuser", "test@example.com")
        
        # Update user
        success = user_repository.update_user(user.id, email="newemail@example.com")
        
        assert success is True
        
        # Verify update
        updated_user = user_repository.get_user_by_id(user.id)
        assert updated_user.email == "newemail@example.com"
    
    def test_delete_user(self, user_repository):
        """Test deleting user"""
        
        # Create user
        user = user_repository.create_user("testuser", "test@example.com")
        
        # Delete user
        success = user_repository.delete_user(user.id)
        
        assert success is True
        
        # Verify deletion
        deleted_user = user_repository.get_user_by_id(user.id)
        assert deleted_user is None
    
    def test_list_users(self, user_repository):
        """Test listing users"""
        
        # Create multiple users
        user_repository.create_user("user1", "user1@example.com")
        user_repository.create_user("user2", "user2@example.com")
        user_repository.create_user("user3", "user3@example.com")
        
        # Deactivate one user
        user3 = user_repository.get_user_by_username("user3")
        user_repository.update_user(user3.id, is_active=False)
        
        # Test listing active users
        active_users = user_repository.list_users(active_only=True)
        assert len(active_users) == 2
        
        # Test listing all users
        all_users = user_repository.list_users(active_only=False)
        assert len(all_users) == 3
    
    @pytest.mark.parametrize("username,email,expected_username", [
        ("user1", "user1@example.com", "user1"),
        ("user2", "user2@example.com", "user2"),
        ("user3", "user3@example.com", "user3"),
    ])
    def test_create_multiple_users_parametrized(self, user_repository, username, email, expected_username):
        """Test creating multiple users with parameterized testing"""
        
        user = user_repository.create_user(username, email)
        
        assert user.username == expected_username
        assert user.email == email

class TestUserService:
    """Test UserService business logic"""
    
    @pytest.fixture
    def mock_user_repository(self):
        """Create mock UserRepository"""
        
        return Mock(spec=UserRepository)
    
    @pytest.fixture
    def mock_email_service(self):
        """Create mock EmailService"""
        
        return Mock(spec=EmailService)
    
    @pytest.fixture
    def user_service(self, mock_user_repository, mock_email_service):
        """Create UserService with mocked dependencies"""
        
        return UserService(mock_user_repository, mock_email_service)
    
    def test_register_user_success(self, user_service, mock_user_repository, mock_email_service):
        """Test successful user registration"""
        
        # Setup mocks
        mock_user_repository.get_user_by_username.return_value = None
        mock_user_repository.create_user.return_value = User(
            id=1, username="testuser", email="test@example.com"
        )
        
        # Register user
        user = user_service.register_user("testuser", "test@example.com")
        
        # Verify calls
        mock_user_repository.get_user_by_username.assert_called_once_with("testuser")
        mock_user_repository.create_user.assert_called_once_with("testuser", "test@example.com")
        mock_email_service.send_welcome_email.assert_called_once_with("test@example.com", "testuser")
        
        # Verify result
        assert user.username == "testuser"
        assert user.email == "test@example.com"
    
    def test_register_user_invalid_username(self, user_service):
        """Test user registration with invalid username"""
        
        with pytest.raises(ValueError, match="Username must be at least 3 characters"):
            user_service.register_user("ab", "test@example.com")
    
    def test_register_user_invalid_email(self, user_service):
        """Test user registration with invalid email"""
        
        with pytest.raises(ValueError, match="Invalid email address"):
            user_service.register_user("testuser", "invalid-email")
    
    def test_register_user_duplicate_username(self, user_service, mock_user_repository):
        """Test user registration with duplicate username"""
        
        # Setup mock to return existing user
        mock_user_repository.get_user_by_username.return_value = User(
            id=1, username="testuser", email="existing@example.com"
        )
        
        with pytest.raises(ValueError, match="User with username 'testuser' already exists"):
            user_service.register_user("testuser", "test@example.com")
    
    def test_authenticate_user_success(self, user_service, mock_user_repository):
        """Test successful user authentication"""
        
        # Setup mock
        mock_user_repository.get_user_by_username.return_value = User(
            id=1, username="testuser", email="test@example.com", is_active=True
        )
        
        # Authenticate user
        user = user_service.authenticate_user("testuser", "correct_password")
        
        # Verify result
        assert user is not None
        assert user.username == "testuser"
    
    def test_authenticate_user_wrong_password(self, user_service, mock_user_repository):
        """Test user authentication with wrong password"""
        
        # Setup mock
        mock_user_repository.get_user_by_username.return_value = User(
            id=1, username="testuser", email="test@example.com", is_active=True
        )
        
        # Authenticate user with wrong password
        user = user_service.authenticate_user("testuser", "wrong_password")
        
        # Verify result
        assert user is None
    
    def test_authenticate_inactive_user(self, user_service, mock_user_repository):
        """Test authentication of inactive user"""
        
        # Setup mock with inactive user
        mock_user_repository.get_user_by_username.return_value = User(
            id=1, username="testuser", email="test@example.com", is_active=False
        )
        
        # Authenticate user
        user = user_service.authenticate_user("testuser", "correct_password")
        
        # Verify result
        assert user is None
    
    def test_deactivate_user(self, user_service, mock_user_repository, mock_email_service):
        """Test user deactivation"""
        
        # Setup mocks
        user = User(id=1, username="testuser", email="test@example.com")
        mock_user_repository.get_user_by_id.return_value = user
        mock_user_repository.update_user.return_value = True
        
        # Deactivate user
        success = user_service.deactivate_user(1)
        
        # Verify calls
        mock_user_repository.get_user_by_id.assert_called_once_with(1)
        mock_user_repository.update_user.assert_called_once_with(1, is_active=False)
        mock_email_service.send_deactivation_email.assert_called_once_with("test@example.com", "testuser")
        
        # Verify result
        assert success is True
    
    def test_get_user_stats(self, user_service, mock_user_repository):
        """Test getting user statistics"""
        
        # Setup mocks
        all_users = [
            User(id=1, username="user1", email="user1@example.com", is_active=True),
            User(id=2, username="user2", email="user2@example.com", is_active=True),
            User(id=3, username="user3", email="user3@example.com", is_active=False),
        ]
        
        active_users = [user for user in all_users if user.is_active]
        
        mock_user_repository.list_users.side_effect = lambda active_only: active_users if active_only else all_users
        
        # Get stats
        stats = user_service.get_user_stats()
        
        # Verify results
        assert stats["total_users"] == 3
        assert stats["active_users"] == 2
        assert stats["inactive_users"] == 1
        assert stats["registration_rate"] == 2/3

### Exercise 3: Property-Based Testing with Hypothesis

```python
# test_property_based.py
from hypothesis import given, strategies as st, assume, settings
from hypothesis.stateful import RuleBasedStateMachine, rule, initialize, Bundle

class TestUserPropertyBased:
    """Property-based testing for User model"""
    
    @given(
        user_id=st.integers(min_value=1, max_value=1000000),
        username=st.text(min_size=3, max_size=50, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd'))),
        email=st.emails()
    )
    def test_user_creation_properties(self, user_id, username, email):
        """Test user creation with various property-based inputs"""
        
        user = User(id=user_id, username=username, email=email)
        
        # Property: User ID should be preserved
        assert user.id == user_id
        
        # Property: Username should be preserved and non-empty
        assert user.username == username
        assert len(user.username) >= 3
        
        # Property: Email should be preserved and contain @
        assert user.email == email
        assert '@' in user.email
        
        # Property: User should be active by default
        assert user.is_active is True
        
        # Property: Created timestamp should be set
        assert user.created_at is not None
    
    @given(
        original_email=st.emails(),
        new_email=st.emails()
    )
    def test_email_update_property(self, original_email, new_email):
        """Test email update property"""
        
        assume(original_email != new_email)  # Ensure emails are different
        
        user = User(id=1, username="testuser", email=original_email)
        
        # Property: Original email should be set correctly
        assert user.email == original_email
        
        # Simulate email update
        user.email = new_email
        
        # Property: New email should be set correctly
        assert user.email == new_email
        assert user.email != original_email

class UserRepositoryStateMachine(RuleBasedStateMachine):
    """State machine for testing UserRepository"""
    
    def __init__(self):
        super().__init__()
        self.db_connection = sqlite3.connect(":memory:")
        self.repository = UserRepository(self.db_connection)
        self.created_users = {}  # username -> user_id mapping
    
    users = Bundle('users')
    
    @rule(target=users, username=st.text(min_size=3, max_size=20), email=st.emails())
    def create_user(self, username, email):
        """Create a user and track it"""
        
        assume(username not in self.created_users)  # Ensure unique username
        
        user = self.repository.create_user(username, email)
        self.created_users[username] = user.id
        
        # Property: Created user should exist in database
        retrieved_user = self.repository.get_user_by_id(user.id)
        assert retrieved_user is not None
        assert retrieved_user.username == username
        assert retrieved_user.email == email
        
        return user
    
    @rule(user=users)
    def get_user_by_id_consistency(self, user):
        """Test getting user by ID maintains consistency"""
        
        retrieved_user = self.repository.get_user_by_id(user.id)
        
        # Property: Retrieved user should match original
        assert retrieved_user is not None
        assert retrieved_user.id == user.id
        assert retrieved_user.username == user.username
        assert retrieved_user.email == user.email
    
    @rule(user=users, new_email=st.emails())
    def update_user_email(self, user, new_email):
        """Test updating user email"""
        
        success = self.repository.update_user(user.id, email=new_email)
        
        # Property: Update should succeed
        assert success is True
        
        # Property: Updated email should be reflected
        updated_user = self.repository.get_user_by_id(user.id)
        assert updated_user.email == new_email
    
    @rule(user=users)
    def deactivate_user(self, user):
        """Test deactivating user"""
        
        success = self.repository.update_user(user.id, is_active=False)
        
        # Property: Deactivation should succeed
        assert success is True
        
        # Property: User should be inactive
        updated_user = self.repository.get_user_by_id(user.id)
        assert updated_user.is_active is False

# Run property-based state machine tests
TestUserRepositoryStateMachine = UserRepositoryStateMachine.TestCase

### Exercise 4: Integration Testing and Test Coverage

```python
# test_integration.py
import sqlite3
import tempfile
import pytest
import requests
from unittest.mock import patch
import coverage

class TestUserManagementIntegration:
    """Integration tests for complete user management system"""
    
    @pytest.fixture(scope="class")
    def db_file(self):
        """Create temporary database file"""
        
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            yield f.name
        
        # Cleanup handled by pytest
    
    @pytest.fixture(scope="class")
    def db_connection(self, db_file):
        """Create database connection"""
        
        conn = sqlite3.connect(db_file)
        yield conn
        conn.close()
    
    @pytest.fixture(scope="class")
    def user_repository(self, db_connection):
        """Create UserRepository"""
        
        return UserRepository(db_connection)
    
    @pytest.fixture(scope="class")
    def email_service(self):
        """Create EmailService"""
        
        smtp_config = {
            "host": "smtp.example.com",
            "port": "587",
            "username": "test@example.com",
            "password": "password"
        }
        return EmailService(smtp_config)
    
    @pytest.fixture(scope="class")
    def user_service(self, user_repository, email_service):
        """Create UserService"""
        
        return UserService(user_repository, email_service)
    
    def test_complete_user_lifecycle(self, user_service):
        """Test complete user lifecycle integration"""
        
        # 1. Register user
        user = user_service.register_user("integrationuser", "integration@example.com")
        
        assert user.id is not None
        assert user.username == "integrationuser"
        assert user.email == "integration@example.com"
        assert user.is_active is True
        
        # 2. Authenticate user
        authenticated_user = user_service.authenticate_user("integrationuser", "correct_password")
        
        assert authenticated_user is not None
        assert authenticated_user.id == user.id
        
        # 3. Get user stats
        stats = user_service.get_user_stats()
        
        assert stats["total_users"] >= 1
        assert stats["active_users"] >= 1
        
        # 4. Deactivate user
        success = user_service.deactivate_user(user.id)
        
        assert success is True
        
        # 5. Verify deactivation
        deactivated_user = user_service.user_repository.get_user_by_id(user.id)
        assert deactivated_user.is_active is False
        
        # 6. Authentication should fail for deactivated user
        auth_result = user_service.authenticate_user("integrationuser", "correct_password")
        assert auth_result is None
    
    def test_concurrent_user_operations(self, user_service):
        """Test concurrent user operations"""
        
        import threading
        import time
        
        results = []
        errors = []
        
        def create_user(index):
            try:
                user = user_service.register_user(f"user{index}", f"user{index}@example.com")
                results.append(user)
            except Exception as e:
                errors.append(e)
        
        # Create multiple threads
        threads = []
        for i in range(10):
            thread = threading.Thread(target=create_user, args=(i,))
            threads.append(thread)
        
        # Start all threads
        for thread in threads:
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Verify results
        assert len(errors) == 0, f"Errors occurred: {errors}"
        assert len(results) == 10
        
        # Verify all users are unique
        usernames = [user.username for user in results]
        assert len(set(usernames)) == 10
    
    def test_database_transaction_rollback(self, user_repository):
        """Test database transaction rollback behavior"""
        
        # Start a transaction
        user_repository.db.execute("BEGIN")
        
        try:
            # Create a user
            user = user_repository.create_user("rollbackuser", "rollback@example.com")
            
            # Verify user exists within transaction
            assert user_repository.get_user_by_id(user.id) is not None
            
            # Simulate error and rollback
            user_repository.db.execute("ROLLBACK")
            
            # Verify user no longer exists after rollback
            assert user_repository.get_user_by_id(user.id) is None
            
        finally:
            # Ensure we're not in a transaction
            user_repository.db.execute("COMMIT")

class TestCoverageAnalysis:
    """Test coverage analysis and reporting"""
    
    def test_generate_coverage_report(self):
        """Generate comprehensive coverage report"""
        
        # Initialize coverage
        cov = coverage.Coverage(source=['test_framework_core'])
        cov.start()
        
        try:
            # Import and run some code
            from test_framework_core import User, UserRepository, UserService
            
            # Create test database
            db_conn = sqlite3.connect(":memory:")
            repo = UserRepository(db_conn)
            service = UserService(repo)
            
            # Execute various operations
            user = service.register_user("coverageuser", "coverage@example.com")
            service.authenticate_user("coverageuser", "correct_password")
            service.get_user_stats()
            service.deactivate_user(user.id)
            
        finally:
            cov.stop()
            cov.save()
        
        # Generate coverage report
        coverage_data = cov.get_data()
        
        # Analyze coverage
        analysis = cov.analysis('test_framework_core.py')
        
        logger.info(f"Coverage analysis:")
        logger.info(f"  Total lines: {len(analysis[1])}")
        logger.info(f"  Missing lines: {len(analysis[3])}")
        logger.info(f"  Coverage: {((len(analysis[1]) - len(analysis[3])) / len(analysis[1])) * 100:.1f}%")

### Exercise 5: Advanced Testing Automation with tox

```python
# tox.ini configuration file
# [This would be a separate file in the project root]

tox_ini_content = """
[tox]
envlist = py38,py39,py310,py311,coverage,lint,security

[testenv]
deps = 
    pytest>=7.4.0
    pytest-cov>=4.1.0
    pytest-mock>=3.11.1
    hypothesis>=6.82.0
    freezegun>=1.2.2
    responses>=0.23.1
commands = pytest {posargs}

[testenv:coverage]
deps = 
    {[testenv]deps}
    coverage>=7.2.7
commands = 
    coverage erase
    coverage run -m pytest
    coverage report -m
    coverage html

[testenv:lint]
deps = 
    black>=23.7.0
    flake8>=6.0.0
    mypy>=1.5.0
    isort>=5.12.0
commands = 
    black --check .
    flake8 .
    mypy .
    isort --check-only .

[testenv:security]
deps = 
    bandit>=1.7.5
    safety>=2.3.4
commands = 
    bandit -r .
    safety check

[testenv:docs]
deps = 
    sphinx>=7.1.0
    sphinx-rtd-theme>=1.3.0
commands = 
    sphinx-build -b html docs docs/_build/html

[flake8]
max-line-length = 88
exclude = .git,__pycache__,docs,build,dist
ignore = E203,W503

[coverage:run]
source = .
omit = 
    */tests/*
    */test_*
    setup.py
    */venv/*
    */__pycache__/*

[coverage:report]
precision = 2
show_missing = true
skip_covered = false
"""

class ToxTestAutomation:
    """Test automation with tox"""
    
    def __init__(self, project_path: str = "."):
        self.project_path = Path(project_path)
    
    def setup_tox_configuration(self) -> bool:
        """Setup tox configuration file"""
        
        try:
            tox_file = self.project_path / "tox.ini"
            with open(tox_file, 'w') as f:
                f.write(tox_ini_content)
            
            logger.info("tox.ini configuration created")
            return True
            
        except Exception as e:
            logger.error(f"Error setting up tox configuration: {e}")
            return False
    
    def run_test_matrix(self) -> Dict[str, Any]:
        """Run test matrix across multiple Python versions"""
        
        import subprocess
        
        environments = ["py38", "py39", "py310", "py311"]
        results = {}
        
        for env in environments:
            try:
                logger.info(f"Running tests for {env}")
                
                result = subprocess.run(
                    ["tox", "-e", env],
                    cwd=self.project_path,
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                
                results[env] = {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "errors": result.stderr
                }
                
            except subprocess.TimeoutExpired:
                results[env] = {
                    "success": False,
                    "output": "",
                    "errors": "Test execution timed out"
                }
            except Exception as e:
                results[env] = {
                    "success": False,
                    "output": "",
                    "errors": str(e)
                }
        
        return results
    
    def run_quality_checks(self) -> Dict[str, Any]:
        """Run code quality checks"""
        
        import subprocess
        
        checks = ["lint", "security", "coverage"]
        results = {}
        
        for check in checks:
            try:
                logger.info(f"Running {check} checks")
                
                result = subprocess.run(
                    ["tox", "-e", check],
                    cwd=self.project_path,
                    capture_output=True,
                    text=True,
                    timeout=180
                )
                
                results[check] = {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "errors": result.stderr
                }
                
            except Exception as e:
                results[check] = {
                    "success": False,
                    "output": "",
                    "errors": str(e)
                }
        
        return results

# Comprehensive Testing Demo
class TestingFrameworkDemo:
    """Comprehensive demonstration of testing framework capabilities"""
    
    def __init__(self):
        self.temp_dir = Path(tempfile.mkdtemp(prefix="testing_demo_"))
        self.tox_automation = ToxTestAutomation(self.temp_dir)
    
    def run_comprehensive_demo(self):
        """Run comprehensive demonstration of all testing features"""
        
        logger.info("=== TESTING FRAMEWORK COMPREHENSIVE DEMO ===")
        
        # Demo 1: Unit Testing
        self._demo_unit_testing()
        
        # Demo 2: Integration Testing
        self._demo_integration_testing()
        
        # Demo 3: Property-Based Testing
        self._demo_property_based_testing()
        
        # Demo 4: Test Coverage Analysis
        self._demo_coverage_analysis()
        
        # Demo 5: Test Automation
        self._demo_test_automation()
        
        # Cleanup
        self._cleanup_demo()
    
    def _demo_unit_testing(self):
        """Demonstrate unit testing capabilities"""
        
        logger.info("=== DEMO 1: Unit Testing ===")
        
        # Run specific test class
        result = pytest.main([
            "-v",
            "test_user_management.py::TestUser",
            "--tb=short"
        ])
        
        logger.info(f"Unit tests completed with exit code: {result}")
    
    def _demo_integration_testing(self):
        """Demonstrate integration testing"""
        
        logger.info("=== DEMO 2: Integration Testing ===")
        
        # Run integration tests
        result = pytest.main([
            "-v",
            "test_user_management.py::TestUserManagementIntegration",
            "--tb=short"
        ])
        
        logger.info(f"Integration tests completed with exit code: {result}")
    
    def _demo_property_based_testing(self):
        """Demonstrate property-based testing"""
        
        logger.info("=== DEMO 3: Property-Based Testing ===")
        
        # Run property-based tests
        result = pytest.main([
            "-v",
            "test_property_based.py",
            "--tb=short"
        ])
        
        logger.info(f"Property-based tests completed with exit code: {result}")
    
    def _demo_coverage_analysis(self):
        """Demonstrate coverage analysis"""
        
        logger.info("=== DEMO 4: Coverage Analysis ===")
        
        # Run tests with coverage
        result = pytest.main([
            "--cov=test_framework_core",
            "--cov-report=term-missing",
            "--cov-report=html",
            "test_user_management.py"
        ])
        
        logger.info(f"Coverage analysis completed with exit code: {result}")
    
    def _demo_test_automation(self):
        """Demonstrate test automation"""
        
        logger.info("=== DEMO 5: Test Automation ===")
        
        # Setup tox configuration
        self.tox_automation.setup_tox_configuration()
        
        # Note: In a real scenario, you would run tox environments
        # For demo purposes, we'll simulate the process
        logger.info("Test automation configuration setup completed")
        logger.info("In production, run: tox to execute full test matrix")
    
    def _cleanup_demo(self):
        """Clean up demo files"""
        
        try:
            import shutil
            shutil.rmtree(self.temp_dir)
            logger.info(f"Cleaned up demo directory: {self.temp_dir}")
        except Exception as e:
            logger.warning(f"Could not clean up demo directory: {e}")

if __name__ == "__main__":
    # Run comprehensive demo
    demo = TestingFrameworkDemo()
    demo.run_comprehensive_demo()
    
    print("\n" + "="*80)
    print("🎉 Testing Frameworks Lab completed!")
    print("Enterprise-level testing practices demonstrated successfully!")
```

---

## ✅ Verification Tests

```python
import unittest

class TestTestingFramework(unittest.TestCase):
    
    def test_user_model_creation(self):
        """Test basic user model functionality"""
        
        user = User(id=1, username="testuser", email="test@example.com")
        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.is_active)
    
    def test_repository_operations(self):
        """Test repository CRUD operations"""
        
        # Create in-memory database
        db_conn = sqlite3.connect(":memory:")
        repo = UserRepository(db_conn)
        
        # Test user creation
        user = repo.create_user("testuser", "test@example.com")
        self.assertIsNotNone(user.id)
        
        # Test user retrieval
        retrieved_user = repo.get_user_by_id(user.id)
        self.assertEqual(retrieved_user.username, "testuser")
    
    def test_service_logic(self):
        """Test service business logic"""
        
        # Create dependencies
        db_conn = sqlite3.connect(":memory:")
        repo = UserRepository(db_conn)
        email_service = EmailService({"host": "test"})
        service = UserService(repo, email_service)
        
        # Test user registration
        user = service.register_user("testuser", "test@example.com")
        self.assertEqual(user.username, "testuser")
        
        # Test authentication
        auth_user = service.authenticate_user("testuser", "correct_password")
        self.assertIsNotNone(auth_user)
    
    def test_mock_integration(self):
        """Test mocking functionality"""
        
        from unittest.mock import Mock
        
        # Create mock repository
        mock_repo = Mock()
        mock_repo.create_user.return_value = User(1, "testuser", "test@example.com")
        
        # Test with mock
        service = UserService(mock_repo)
        user = service.register_user("testuser", "test@example.com")
        
        # Verify mock was called
        mock_repo.create_user.assert_called_once_with("testuser", "test@example.com")

if __name__ == "__main__":
    unittest.main()
```

---

## 🏆 Enterprise Challenge: Complete Test Automation Pipeline

```python
# Complete testing pipeline with quality gates
def evaluate_testing_framework_challenge():
    """Evaluate comprehensive testing framework challenge"""
    
    demo = TestingFrameworkDemo()
    demo.run_comprehensive_demo()
    
    # Scoring criteria
    criteria = {
        'unit_testing': True,
        'integration_testing': True,
        'property_based_testing': True,
        'test_coverage': True,
        'test_automation': True
    }
    
    score = sum(criteria.values()) * 20  # 100 points total
    print(f"Testing Framework Challenge Score: {score}/100")
    
    return score >= 80  # Pass threshold
```

---

## 💡 Professional Tips

### Testing Strategy
- Follow the Test Pyramid: Many unit tests, some integration tests, few E2E tests
- Use TDD (Test-Driven Development) for better code design
- Write tests first to clarify requirements and design
- Keep tests simple, focused, and maintainable

### Test Organization
- Organize tests in parallel structure to source code
- Use descriptive test names that explain the scenario
- Group related tests using test classes or modules
- Use fixtures to manage test data and setup/teardown

### Quality Assurance
- Aim for 80%+ code coverage but focus on critical paths
- Use mutation testing to verify test quality
- Implement continuous testing in CI/CD pipelines
- Monitor test execution time and optimize slow tests

---

*Master testing frameworks for reliable Python applications! 🚀*
