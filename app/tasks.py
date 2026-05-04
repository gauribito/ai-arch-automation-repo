import time
import random
from celery.utils.log import get_task_logger
from app.celery_app import celery_app

logger = get_task_logger(__name__)


@celery_app.task(bind=True, max_retries=3)
def process_order(self, order_id: int):
    try:
        logger.info(f"Starting order {order_id}")

        # Simulate random failure
        if random.random() < 0.3:
            raise ValueError("Random failure occurred")

        time.sleep(2)

        logger.info(f"Completed order {order_id}")
        return {"order_id": order_id, "status": "completed"}

    except Exception as exc:
        logger.warning(f"Retrying order {order_id}...")
        raise self.retry(exc=exc, countdown=5)


@celery_app.task
def send_email(email: str):
    logger.info(f"Sending email to {email}")
    time.sleep(1)
    logger.info(f"Email sent to {email}")
    return {"email": email, "status": "sent"}