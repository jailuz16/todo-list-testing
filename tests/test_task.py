import pytest
from src.task import TaskStatus, TaskPriority, Task

class TestTaskEnums:
    """Test cases for Task enums"""
    
    def test_task_status_enum(self):
        """Test TaskStatus enum values"""
        assert TaskStatus.PENDING.value == "pending"
        assert TaskStatus.IN_PROGRESS.value == "in_progress" 
        assert TaskStatus.COMPLETED.value == "completed"
    
    def test_task_priority_enum(self):
        """Test TaskPriority enum values"""
        assert TaskPriority.LOW.value == "low"
        assert TaskPriority.MEDIUM.value == "medium"
        assert TaskPriority.HIGH.value == "high"

class TestTask:
    """Test cases for Task class"""
    
    def test_task_creation(self):
        """Test basic task creation"""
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
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task(id=1, title="")
        
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task(id=1, title="   ")
    
    def test_task_title_length_validation(self):
        """Test validation for title length"""
        long_title = "a" * 101
        with pytest.raises(ValueError, match="Title cannot exceed 100 characters"):
            Task(id=1, title=long_title)
    
    def test_update_status(self):
        """Test updating task status"""
        task = Task(id=1, title="Test Task")
        
        task.update_status(TaskStatus.IN_PROGRESS)
        assert task.status == TaskStatus.IN_PROGRESS
        
        task.update_status(TaskStatus.COMPLETED)
        assert task.status == TaskStatus.COMPLETED
    
    def test_update_priority(self):
        """Test updating task priority"""
        task = Task(id=1, title="Test Task")
        
        task.update_priority(TaskPriority.HIGH)
        assert task.priority == TaskPriority.HIGH
        
        task.update_priority(TaskPriority.LOW)
        assert task.priority == TaskPriority.LOW
    
    def test_to_dict(self):
        """Test converting task to dictionary"""
        task = Task(
            id=1, 
            title="Test Task", 
            description="Test Description",
            priority=TaskPriority.HIGH,
            status=TaskStatus.IN_PROGRESS
        )
        
        task_dict = task.to_dict()
        
        expected_dict = {
            'id': 1,
            'title': 'Test Task',
            'description': 'Test Description',
            'priority': 'high',
            'status': 'in_progress'
        }
        
        assert task_dict == expected_dict
