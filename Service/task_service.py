from Models.Task import Task
from Models.Queue import Queue
from Models.Graph import Graph
from Models.Stack import Stack


class Task_Service:
    def __init__(self):
        self.tasks = []
        self.task_queue = Queue()
        self.task_stack = Stack()

    def create_task(self, id, title, description):
        task = Task(id, title, description)
        self.tasks.append(task)
        self.task_queue.enqueue(task)
        return task

    def complete_task(self):
        if not self.task_queue.is_empty():
            task = self.task_queue.dequeue()
            self.task_stack.push(task)
            return task
        return None

    def assign_task(self,task_id,user):
        for task in self.tasks:
            if task.id==task_id:
                task.user=user
                return task
        return None