import os

from flask import Flask, abort
from airboxhq import Airbox, AirboxError

app = Flask(__name__)
client = Airbox(api_key=os.environ["AIRBOX_API_KEY"])


@app.post("/send-text")
def send_text():
    try:
        data = client.messages.send_text(
            to="+77011234567",
            body="Hello! Your order #1042 is ready, and you can pick it up today until 8 pm.",
            channel="whatsapp",
            idempotency_key="order-1042",
        )
    except AirboxError as error:
        abort(502, str(error))

    return data
