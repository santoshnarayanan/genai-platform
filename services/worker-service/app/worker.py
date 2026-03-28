"""
Worker Service for the GenAI Platform.

Responsibilities:
- Consume tasks from RabbitMQ
- Process background AI workloads
- Execute embedding generation
- Handle document ingestion pipelines
- Run long-running AI jobs

This keeps heavy workloads away from the API service.
"""

import json
import os
import pika
import time

from loguru import logger


# ------------------------------------------------------
# Environment Configuration
# ------------------------------------------------------

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "guest")
RABBITMQ_PASSWORD = os.getenv("RABBITMQ_PASSWORD", "guest")

TASK_QUEUE = "ai_tasks"


# ------------------------------------------------------
# RabbitMQ Connection
# ------------------------------------------------------

def create_connection():
    """
    Establish RabbitMQ connection.
    """

    credentials = pika.PlainCredentials(
        RABBITMQ_USER,
        RABBITMQ_PASSWORD
    )

    parameters = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=RABBITMQ_PORT,
        credentials=credentials
    )

    while True:
        try:
            connection = pika.BlockingConnection(parameters)
            logger.info("Connected to RabbitMQ")
            return connection
        except pika.exceptions.AMQPConnectionError:
            logger.warning("RabbitMQ not ready, retrying in 5 seconds...")
            time.sleep(5)


# ------------------------------------------------------
# Task Processor
# ------------------------------------------------------

def process_task(task: dict):
    """
    Process incoming tasks from queue.
    """

    task_type = task.get("type")

    logger.info(f"Processing task: {task_type}")

    if task_type == "embedding":

        text = task.get("text", "")

        logger.info(f"Generating embedding for text length: {len(text)}")

        # Placeholder logic (real embedding handled by Model Gateway later)
        time.sleep(2)

        logger.info("Embedding task completed")

    elif task_type == "ingestion":

        file_path = task.get("file_path")

        logger.info(f"Ingesting document: {file_path}")

        # Placeholder for ingestion pipeline
        time.sleep(3)

        logger.info("Ingestion completed")

    elif task_type == "rag":

        query = task.get("query")

        logger.info(f"Running RAG pipeline for query: {query}")

        # Placeholder RAG logic
        time.sleep(2)

        logger.info("RAG task completed")

    else:
        logger.warning(f"Unknown task type: {task_type}")


# ------------------------------------------------------
# RabbitMQ Callback
# ------------------------------------------------------

def callback(ch, method, properties, body):
    """
    RabbitMQ message callback.
    """

    try:

        task = json.loads(body)

        process_task(task)

        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:

        logger.error(f"Task failed: {e}")

        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)


# ------------------------------------------------------
# Worker Main Loop
# ------------------------------------------------------

def start_worker():
    """
    Start RabbitMQ worker loop.
    """

    logger.info("Starting AI worker service...")

    connection = create_connection()
    channel = connection.channel()

    channel.queue_declare(queue=TASK_QUEUE, durable=True)

    channel.basic_qos(prefetch_count=1)

    channel.basic_consume(
        queue=TASK_QUEUE,
        on_message_callback=callback
    )

    logger.info(f"Waiting for tasks in queue: {TASK_QUEUE}")

    channel.start_consuming()


# ------------------------------------------------------
# Entry Point
# ------------------------------------------------------

if __name__ == "__main__":
    start_worker()