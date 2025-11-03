from typing import List, Optional, Dict
from .task import Task, TaskStatus, TaskPriority

class TaskManager:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1
    
    def add_task(self, title: str) -> Task:
        """Add a new task to the manager"""
        task = Task(
            id=self._next_id,
            title=title
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get task by ID"""
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return list(self._tasks.values())
    
    @property
    def task_count(self) -> int:
        """Get total number of tasks"""
        return len(self._tasks)
    
    def update_task_status(self, task_id: int, new_status: TaskStatus) -> bool:
        """Update task status"""
        task = self.get_task(task_id)
        if task:
            task.status = new_status
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID"""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get tasks filtered by status"""
        return [task for task in self._tasks.values() if task.status == status]