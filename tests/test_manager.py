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
    
    def test_update_task_status(self):
        """Test updating task status"""
        manager = TaskManager()
        task = manager.add_task("Test Task")
        
        # Successful update
        assert manager.update_task_status(task.id, TaskStatus.IN_PROGRESS) == True
        assert task.status == TaskStatus.IN_PROGRESS
        
        # Failed update (nonexistent task)
        assert manager.update_task_status(999, TaskStatus.COMPLETED) == False
    
    def test_delete_task(self):
        """Test deleting tasks"""
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        
        assert manager.task_count == 2
        
        # Successful deletion
        assert manager.delete_task(task1.id) == True
        assert manager.task_count == 1
        assert manager.get_task(task1.id) is None
        
        # Failed deletion
        assert manager.delete_task(999) == False
        assert manager.task_count == 1
    
    def test_get_tasks_by_status(self):
        """Test filtering tasks by status"""
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        
        manager.update_task_status(task1.id, TaskStatus.COMPLETED)
        # task2 remains PENDING
        
        completed_tasks = manager.get_tasks_by_status(TaskStatus.COMPLETED)
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        
        assert len(completed_tasks) == 1
        assert completed_tasks[0].id == task1.id
        assert len(pending_tasks) == 1
        assert pending_tasks[0].id == task2.id