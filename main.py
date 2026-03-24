from Service.user_service import User_Service
from Service.task_service import Task_Service

def main():
    task_service=Task_Service()
    user_service=User_Service()

    user_service.add_user(123,"avish","avish@cool.com")


    task_service.create_task(1,"Learn OOPs","From beginning")
    task_service.create_task(2,"Learn DSA","From start")
    task_service.create_task(3,"Learn Artificial Intelligence","From scratch")
    task_service.create_task(4,"Learn Machine Learning","From scratch")

    user=user_service.get_user(123)

    task_service.assign_task(1, user)
    task_service.assign_task(2, user)
    task_service.assign_task(3, user)
    task_service.assign_task(4, user)

    print("Pending Task: \n")

    for task in task_service.tasks:
        if task not in task_service.task_stack.items:
            print(f"{task.id} - {task.title} - {task.user.name}")

    print("\nCompleting Tasks:\n")


    while not task_service.task_queue.is_empty():
        task = task_service.complete_task()
        print(f"{task.id} - {task.title} - {task.user.name}")

    print("\nCompleted Tasks (Last Done First):\n")

    while not task_service.task_stack.is_empty():
        task = task_service.task_stack.pop()
        print(f"{task.id} - {task.title} - {task.user.name}")

if __name__=="__main__":
    main()
