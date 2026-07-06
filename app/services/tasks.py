from app.worker import celery_app
from datetime import datetime


@celery_app.task(name="send_deadline_reminder")
def send_deadline_reminder(task_id: int, task_title: str, deadline: str):
    print(f"[{datetime.now()}] Напоминание о задаче #{task_id}: '{task_title}'")
    print(f"Дедлайн: {deadline}")
    print("Email отправлен! (заглушка)")
    return {"status": "sent", "task_id": task_id}


@celery_app.task(name="generate_tasks_report")
def generate_tasks_report(user_id: int, tasks_count: int):
    print(f"[{datetime.now()}] Генерация отчёта для пользователя #{user_id}")
    print(f"Всего задач: {tasks_count}")
    return {"status": "done", "user_id": user_id, "tasks_count": tasks_count}