from typing import List, Optional
from .task import Task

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