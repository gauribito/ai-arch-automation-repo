from app.tasks import process_order, send_email


def queue_orders():
    for i in range(5):
        result = process_order.delay(i)
        print(f"Queued order {i}, task id: {result.id}")


def queue_emails():
    emails = ["user1@example.com", "user2@example.com"]

    for email in emails:
        result = send_email.delay(email)
        print(f"Queued email to {email}, task id: {result.id}")


if __name__ == "__main__":
    queue_orders()
    queue_emails()