import pytest
from src.task import TaskStatus, TaskPriority

class TestTaskEnums:
    """Test cases for Task enums"""
    
    def test_task_status_enum(self):
        """Test TaskStatus enum values"""
        # Este test FALLARÁ porque los enums no existen aún
        assert TaskStatus.PENDING.value == "pending"
        assert TaskStatus.IN_PROGRESS.value == "in_progress" 
        assert TaskStatus.COMPLETED.value == "completed"
    
    def test_task_priority_enum(self):
        """Test TaskPriority enum values"""
        # Este también FALLARÁ
        assert TaskPriority.LOW.value == "low"
        assert TaskPriority.MEDIUM.value == "medium"
        assert TaskPriority.HIGH.value == "high"
class TestTask:
    """Test cases for Task class"""
    
    def test_task_creation(self):
        """Test basic task creation"""
        # Este test FALLARÁ porque la clase Task no existe
        task = Task(id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.status == TaskStatus.PENDING
        assert task.priority == TaskPriority.MEDIUM
        assert task.description is None
    
    def test_task_creation_with_description(self):
        """Test task creation with description"""
        task = Task(
            id=1, 
            title="Test Task", 
            description="Test Description",
            priority=TaskPriority.HIGH
        )
        
        assert task.description == "Test Description"
        assert task.priority == TaskPriority.HIGH
    
    def test_task_empty_title_validation(self):
        """Test validation for empty title"""
        # Este test debería fallar con título vacío
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task(id=1, title="")