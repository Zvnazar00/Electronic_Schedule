import pytest
from unittest.mock import Mock, MagicMock
from BusinessLogicLayer.models.business_models import User, UserRole
from DataAccessLayer.unit_of_work import IUnitOfWork


@pytest.fixture
def mock_user():
    return User(
        id=1,
        username="test_user",
        email="test@example.com",
        full_name="Test User",
        role=UserRole.ADMINISTRATOR,
        created_at=None,
        updated_at=None
    )


@pytest.fixture
def mock_teacher_user():
    return User(
        id=2,
        username="teacher",
        email="teacher@example.com",
        full_name="Test Teacher",
        role=UserRole.TEACHER,
        created_at=None,
        updated_at=None
    )


@pytest.fixture
def mock_student_user():
    return User(
        id=3,
        username="student",
        email="student@example.com",
        full_name="Test Student",
        role=UserRole.STUDENT,
        created_at=None,
        updated_at=None
    )


@pytest.fixture
def mock_unit_of_work():
    uow = Mock(spec=IUnitOfWork)
    uow._session = Mock()
    uow.schedules = Mock()
    uow.users = Mock()
    uow.teachers = Mock()
    uow.groups = Mock()
    uow.disciplines = Mock()
    uow.auditoriums = Mock()
    return uow
