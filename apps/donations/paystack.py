import requests
from django.conf import settings


class PaystackClient:
    def __init__(self):
        self.base_url = settings.PAYSTACK_BASE_URL.rstrip("/")
        self.secret_key = settings.PAYSTACK_SECRET_KEY

    @property
    def headers(self):
        return {
            "Authorization": f"Bearer {self.secret_key}",
            "Content-Type": "application/json",
        }

    def initialize_transaction(self, payload):
        return requests.post(
            f"{self.base_url}/transaction/initialize",
            json=payload,
            headers=self.headers,
            timeout=30,
        )

    def verify_transaction(self, reference):
        return requests.get(
            f"{self.base_url}/transaction/verify/{reference}",
            headers=self.headers,
            timeout=30,
        )
