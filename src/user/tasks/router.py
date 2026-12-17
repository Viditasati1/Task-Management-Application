from fastapi import APIRouter,Depends,status
from src.user.tasks import controllers 
from src.user.tasks.dtos import TaskSchema,TaskUpdateSchema,TaskResponseSchema
from src.user.utils.db import get_db
from typing import List
task_routes=APIRouter(prefix="/tasks")



@task_routes.post("/create",response_model=TaskResponseSchema,status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema,db=Depends(get_db)):
        return controllers.create_task(body,db)


@task_routes.get("/all_tasks",response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_tasks(db=Depends(get_db)):
        return controllers.get_tasks(db)


@task_routes.get("/one_task/{task_id}",response_model=TaskResponseSchema ,status_code=status.HTTP_200_OK)
def get_one_task(task_id:int,db=Depends(get_db)):
        return controllers.get_one_task(task_id,db)



@task_routes.put("/update_task/{task_id}",response_model=TaskResponseSchema,status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema,task_id:int,db=Depends(get_db)):
        return controllers.update_task(body,task_id,db)



@task_routes.delete("/delete_task/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,db=Depends(get_db)):
        return controllers.delete_task(task_id,db)


@task_routes.patch("/update_task_particularpart/{task_id}",status_code=status.HTTP_201_CREATED)
def update_task_particularfield(body:TaskUpdateSchema,task_id:int,db=Depends(get_db)):
        return controllers.update_task_particularfield(body,task_id,db)

