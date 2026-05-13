from dataclasses import dataclass
import json
from json import JSONDecodeError
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


BookingData = dict[str, str]
NotificationResult = dict[str, Any]


@dataclass(frozen=True)
class TelegramNotifier:
    bot_token: str | None
    chat_id: str | None
    timeout_seconds: int = 10

    async def send_booking_request(self, booking: BookingData) -> NotificationResult:
        if not self.bot_token or not self.chat_id:
            return {
                "sent": False,
                "skipped": True,
                "reason": "missing_telegram_config",
            }

        return self._send_text(format_booking_message(booking))

    def _send_text(self, text: str) -> NotificationResult:
        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        body = urlencode(
            {
                "chat_id": self.chat_id,
                "text": text,
                "disable_web_page_preview": "true",
            }
        ).encode("utf-8")
        request = Request(
            url,
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                response_body = response.read().decode("utf-8")
        except HTTPError as error:
            return {
                "sent": False,
                "skipped": False,
                "reason": f"telegram_http_error_{error.code}",
            }
        except URLError:
            return {
                "sent": False,
                "skipped": False,
                "reason": "telegram_network_error",
            }
        except TimeoutError:
            return {
                "sent": False,
                "skipped": False,
                "reason": "telegram_timeout",
            }

        try:
            payload = json.loads(response_body)
        except JSONDecodeError:
            return {
                "sent": False,
                "skipped": False,
                "reason": "telegram_invalid_response",
            }

        if payload.get("ok") is True:
            return {"sent": True, "skipped": False}

        return {
            "sent": False,
            "skipped": False,
            "reason": "telegram_api_error",
        }


def format_booking_message(booking: BookingData) -> str:
    comment = booking["comment"] or "Не указан"
    return "\n".join(
        (
            "✨ Новая заявка — Lumi Beauty Studio",
            "",
            f"Клиент: {booking['name']}",
            f"Телефон: {booking['phone']}",
            f"Услуга: {booking['service']}",
            f"Желаемая дата: {booking['date']}",
            f"Комментарий: {comment}",
            "",
            "Свяжитесь с клиентом и подтвердите запись вручную.",
        )
    )
