import pytest
from src.task_manager import TaskManager
from src.task import TaskStatus, TaskPriority

class TestTaskManager:
    """Test cases for TaskManager class"""
    
    def test_initial_state(self):
        """Test initial state of TaskManager"""
        manager = TaskManager()
        assert manager.task_count == 0
        assert manager.get_all_tasks() == []
    
    def test_add_task(self):
        """Test adding a task"""
        manager = TaskManager()
        task = manager.add_task("Test Task")
        
        assert task.title == "Test Task"
        assert manager.task_count == 1
    
    def test_get_task(self):
        """Test getting a task by ID"""
        manager = TaskManager()
        task = manager.add_task("Test Task")
        
        retrieved_task = manager.get_task(task.id)
        assert retrieved_task == task
    
    def test_get_nonexistent_task(self):
        """Test getting a task that doesn't exist"""
        manager = TaskManager()
        assert manager.get_task(999) is None