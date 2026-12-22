from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import TypedDict

from django.core.mail import EmailMessage
from django.core.mail import EmailMultiAlternatives

if TYPE_CHECKING:
    from email.mime.base import MIMEBase

    from django.core.mail.message import _AttachmentContent
    from django.core.mail.message import _AttachmentTuple
    from django.utils.functional import _StrOrPromise


class RequiredEmailMessageData(TypedDict):
    cc: list[str]
    subject: _StrOrPromise
    body: _StrOrPromise
    from_email: str
    to: list[str]
    bcc: list[str]
    attachments: list[MIMEBase | _AttachmentTuple]
    headers: dict[str, str]
    reply_to: list[str]


class EmailMessageData(RequiredEmailMessageData, total=False):
    alternatives: list[tuple[_AttachmentContent, str]]
    encoding: str | None


def to_dict(email_message: EmailMessage) -> EmailMessageData:
    email_message_data: EmailMessageData = {
        "cc": email_message.cc,
        "subject": email_message.subject,
        "body": email_message.body,
        "from_email": email_message.from_email,
        "to": email_message.to,
        "bcc": email_message.bcc,
        "attachments": email_message.attachments,
        "headers": email_message.extra_headers,
        "reply_to": email_message.reply_to,
        "encoding": email_message.encoding,
    }
    if isinstance(email_message, EmailMultiAlternatives):
        email_message_data["alternatives"] = email_message.alternatives
    return email_message_data


def from_dict(email_message_data: EmailMessageData) -> EmailMessage:
    kwargs: dict[str, Any] = dict(email_message_data)
    encoding = kwargs.pop("encoding", None)
    if alternatives := kwargs.pop("alternatives", None):
        email_message = EmailMultiAlternatives(alternatives=alternatives, **kwargs)
    else:
        email_message = EmailMessage(**kwargs)
    email_message.encoding = encoding
    return email_message
