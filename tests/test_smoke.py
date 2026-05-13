from fastapi.testclient import TestClient

from app.services.telegram import format_booking_message
from app.main import app


class SpyTelegramNotifier:
    calls = []

    def __init__(self, bot_token, chat_id):
        self.bot_token = bot_token
        self.chat_id = chat_id

    async def send_booking_request(self, booking):
        self.__class__.calls.append(booking)
        return {"sent": True, "skipped": False}


def test_home_page_returns_success():
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert "Lumi Beauty Studio" in response.text


def test_home_page_title_is_rendered_without_template_markers():
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert "<title>Lumi Beauty Studio — запись в студию красоты</title>" in response.text
    assert "{{" not in response.text
    assert "}}" not in response.text


def test_home_page_contains_key_sections():
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    for section_id in (
        "services",
        "prices",
        "masters",
        "reviews",
        "faq",
        "booking",
        "contacts",
    ):
        assert f'id="{section_id}"' in response.text


def test_valid_booking_post_with_missing_telegram_config_returns_success_message(monkeypatch):
    monkeypatch.setattr(
        "app.routes.booking.get_settings",
        lambda: type(
            "Settings",
            (),
            {
                "app_name": "Lumi Beauty Studio",
                "telegram_bot_token": None,
                "telegram_chat_id": None,
            },
        )(),
    )
    client = TestClient(app)

    response = client.post(
        "/booking",
        data={
            "name": "Анна",
            "phone": "+7 999 123-45-67",
            "service": "Архитектура бровей",
            "date": "18 мая после 16:00",
            "comment": "Хочу мягкую форму бровей",
        },
    )

    assert response.status_code == 200
    assert "Спасибо, заявка отправлена" in response.text
    assert "Lumi Beauty Studio" in response.text


def test_invalid_booking_post_returns_validation_errors_and_skips_telegram(monkeypatch):
    SpyTelegramNotifier.calls = []
    monkeypatch.setattr("app.routes.booking.TelegramNotifier", SpyTelegramNotifier)
    client = TestClient(app)

    response = client.post(
        "/booking",
        data={
            "name": "А",
            "phone": "abc",
            "service": "",
            "date": "",
            "comment": "Проверка ошибок",
        },
    )

    assert response.status_code == 200
    assert "Имя должно быть не короче 2 символов." in response.text
    assert "Укажите телефон в реалистичном формате." in response.text
    assert "Выберите услугу." in response.text
    assert "Укажите желаемую дату или временное окно." in response.text
    assert SpyTelegramNotifier.calls == []


def test_telegram_message_format_includes_booking_fields():
    message = format_booking_message(
        {
            "name": "Анна",
            "phone": "+7 999 123-45-67",
            "service": "Архитектура бровей",
            "date": "18 мая после 16:00",
            "comment": "Хочу мягкую форму бровей",
        }
    )

    assert "✨ Новая заявка — Lumi Beauty Studio" in message
    assert "Анна" in message
    assert "+7 999 123-45-67" in message
    assert "Архитектура бровей" in message
    assert "18 мая после 16:00" in message
    assert "Хочу мягкую форму бровей" in message
    assert "Свяжитесь с клиентом и подтвердите запись вручную." in message


def test_valid_booking_with_config_uses_telegram_notifier(monkeypatch):
    SpyTelegramNotifier.calls = []
    monkeypatch.setattr("app.routes.booking.TelegramNotifier", SpyTelegramNotifier)
    monkeypatch.setattr(
        "app.routes.booking.get_settings",
        lambda: type(
            "Settings",
            (),
            {
                "app_name": "Lumi Beauty Studio",
                "telegram_bot_token": "test-token",
                "telegram_chat_id": "test-chat",
            },
        )(),
    )
    client = TestClient(app)

    response = client.post(
        "/booking",
        data={
            "name": "Анна",
            "phone": "+7 999 123-45-67",
            "service": "Архитектура бровей",
            "date": "18 мая после 16:00",
            "comment": "Хочу мягкую форму бровей",
        },
    )

    assert response.status_code == 200
    assert "Спасибо, заявка отправлена" in response.text
    assert SpyTelegramNotifier.calls == [
        {
            "name": "Анна",
            "phone": "+7 999 123-45-67",
            "service": "Архитектура бровей",
            "date": "18 мая после 16:00",
            "comment": "Хочу мягкую форму бровей",
        }
    ]


def test_ajax_valid_booking_returns_json(monkeypatch):
    SpyTelegramNotifier.calls = []
    monkeypatch.setattr("app.routes.booking.TelegramNotifier", SpyTelegramNotifier)
    monkeypatch.setattr(
        "app.routes.booking.get_settings",
        lambda: type(
            "Settings",
            (),
            {
                "app_name": "Lumi Beauty Studio",
                "telegram_bot_token": "test-token",
                "telegram_chat_id": "test-chat",
            },
        )(),
    )
    client = TestClient(app)

    response = client.post(
        "/booking",
        headers={"X-Requested-With": "fetch", "Accept": "application/json"},
        data={
            "name": "Анна",
            "phone": "+7 999 123-45-67",
            "service": "Архитектура бровей",
            "date": "18 мая после 16:00",
            "comment": "Хочу мягкую форму бровей",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "ok": True,
        "message": "Спасибо, заявка отправлена. Администратор Lumi Beauty Studio свяжется с вами для ручного подтверждения записи.",
        "notification_sent": True,
    }
    assert len(SpyTelegramNotifier.calls) == 1


def test_ajax_invalid_booking_returns_json_errors_and_skips_telegram(monkeypatch):
    SpyTelegramNotifier.calls = []
    monkeypatch.setattr("app.routes.booking.TelegramNotifier", SpyTelegramNotifier)
    client = TestClient(app)

    response = client.post(
        "/booking",
        headers={"X-Requested-With": "fetch", "Accept": "application/json"},
        data={
            "name": "А",
            "phone": "telegram-user",
            "service": "",
            "date": "",
            "comment": "Проверка ошибок",
        },
    )

    assert response.status_code == 200
    assert response.json()["ok"] is False
    assert response.json()["message"] == "Проверьте поля формы."
    assert response.json()["errors"] == {
        "name": "Имя должно быть не короче 2 символов.",
        "phone": "Укажите телефон в реалистичном формате.",
        "service": "Выберите услугу.",
        "date": "Укажите желаемую дату или временное окно.",
    }
    assert SpyTelegramNotifier.calls == []
