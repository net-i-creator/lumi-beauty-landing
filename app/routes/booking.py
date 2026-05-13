import re
from pathlib import Path

from fastapi import APIRouter, Form, Request
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates

from app.config import get_settings
from app.services.telegram import TelegramNotifier


TEMPLATES_DIR = Path(__file__).resolve().parents[1] / "templates"
PHONE_PATTERN = re.compile(r"^\+?[0-9][0-9\s().-]{8,20}$")

router = APIRouter()
templates = Jinja2Templates(directory=TEMPLATES_DIR)


def _clean(value: str) -> str:
    return value.strip()


def _validate_booking(form_data: dict[str, str]) -> dict[str, str]:
    errors: dict[str, str] = {}

    if len(form_data["name"]) < 2:
        errors["name"] = "Имя должно быть не короче 2 символов."

    if not PHONE_PATTERN.fullmatch(form_data["phone"]):
        errors["phone"] = "Укажите телефон в реалистичном формате."

    if not form_data["service"]:
        errors["service"] = "Выберите услугу."

    if not form_data["date"]:
        errors["date"] = "Укажите желаемую дату или временное окно."

    return errors


@router.post("/booking")
async def create_booking_request(
    request: Request,
    name: str = Form(""),
    phone: str = Form(""),
    service: str = Form(""),
    date: str = Form(""),
    comment: str = Form(""),
):
    form_data = {
        "name": _clean(name),
        "phone": _clean(phone),
        "service": _clean(service),
        "date": _clean(date),
        "comment": _clean(comment),
    }
    errors = _validate_booking(form_data)
    is_ajax = _is_ajax_request(request)

    if errors and is_ajax:
        return JSONResponse(
            {
                "ok": False,
                "message": "Проверьте поля формы.",
                "errors": errors,
            }
        )

    context = {
        "page_title": "Lumi Beauty Studio",
        "errors": errors,
        "form_data": form_data,
        "success_message": "",
    }

    if not errors:
        settings = get_settings()
        notification_result = await TelegramNotifier(
            bot_token=settings.telegram_bot_token,
            chat_id=settings.telegram_chat_id,
        ).send_booking_request(form_data)
        success_message = _build_success_message(notification_result)

        if is_ajax:
            return JSONResponse(
                {
                    "ok": True,
                    "message": success_message,
                    "notification_sent": notification_result.get("sent") is True,
                }
            )

        context["notification_result"] = notification_result
        context["success_message"] = success_message
        context["form_data"] = {}

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context=context,
    )


def _is_ajax_request(request: Request) -> bool:
    requested_with = request.headers.get("x-requested-with", "")
    accept = request.headers.get("accept", "")
    return requested_with.lower() == "fetch" or "application/json" in accept


def _build_success_message(notification_result: dict[str, object]) -> str:
    if notification_result.get("sent") is True:
        return (
            "Спасибо, заявка отправлена. Администратор Lumi Beauty Studio свяжется с вами для ручного подтверждения записи."
        )

    if notification_result.get("skipped") is True:
        return (
            "Спасибо, заявка отправлена в локальном режиме. Telegram-уведомление не отправлено, потому что настройки бота не заданы."
        )

    return (
        "Спасибо, заявка отправлена, но Telegram-уведомление администратору не доставлено. "
        "Пожалуйста, свяжитесь со студией напрямую, если вам нужен срочный ответ."
    )
