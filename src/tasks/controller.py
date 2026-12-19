from src.tasks.dtos import TaskCreateDto
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from src.users.models import UserModel
from fastapi import HTTPException


def create_task(body: TaskCreateDto, db: Session, user: UserModel):
    # print(body.model_dump())
    data = body.model_dump()
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"],
        user_id=user.id,
    )

    db.add(new_task)
    db.commit()

    db.refresh(new_task)

    # return {
    #     "status": "Task Created Successfully",
    #     "data": new_task
    # }
    return new_task


def get_tasks(db: Session,user:UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    # return {
    #     "status": "All Tasks",
    #     "data": tasks
    # }
    return tasks


def get_task_by_id(task_id: int, db: Session):
    task = db.query(TaskModel).get(task_id)

    if not task:
        raise HTTPException(404, detail="Task not Found")

    # return {
    #     "status":"Task Fetched Successfully..!",
    #     "data":task
    # }
    return task


def update_task(task_id: int, body: TaskCreateDto, db: Session,user:UserModel):
    task = db.query(TaskModel).get(task_id)

    if not task:
        raise HTTPException(404, detail="Task Not Found")

    if task.user_id != user.id:
        raise HTTPException(401,detail="You Are Not Allowed To Update This Task")

    # one way: but all field become required
    # task.title = body.title
    # task.description = body.description
    # task.is_completed = body.is_completed

    # second way: any no. of fields can be updated
    body = body.model_dump()

    for field, value in body.items():
        setattr(task, field, value)

    db.add(task)
    db.commit()
    db.refresh(task)

    # return {
    #     "status": "Task Updated Successfully",
    #     "data": task
    # }
    return task


# delete task controller
def delete_task(task_id: int, db: Session,user:UserModel):
    task = db.query(TaskModel).get(task_id)

    if not task:
        raise HTTPException(404, detail="Task Not Found")

    if task.user_id != user.id:
        raise HTTPException(401,detail="You Are Not Allowed To Delete This Task")

    db.delete(task)
    db.commit()

    # return {
    #     "status": "Task Deleted Successfully"
    # }

    return None
