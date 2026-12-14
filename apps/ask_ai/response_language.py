"""Fork addition (Hegik/NewsBlur): answer in a configured language.

Set AI_RESPONSE_LANGUAGE (e.g. "Deutsch") in local_settings.py. Every LLMProvider
subclass then appends LANGUAGE_NOTE to the system message of each request, so Ask AI,
Daily Briefing, Web Feed and the other AI features answer in that language without
touching their individual prompts. Unset, requests are passed through unchanged.
"""

import functools

from django.conf import settings

# Structural parts stay untouched: the briefing parses <h3 data-section="KEY">,
# Web Feed parses JSON with CSS selectors.
LANGUAGE_NOTE = (
    "Always write every human-readable part of your response in {language}, even if the "
    "articles, the user's question or these instructions are in English. Do not translate "
    "HTML tags or attribute values (such as data-section keys), JSON keys, CSS selectors, "
    "URLs, code or proper names."
)


def add_language_instruction(messages, language=None):
    language = language if language is not None else getattr(settings, "AI_RESPONSE_LANGUAGE", None)
    if not language:
        return messages
    note = LANGUAGE_NOTE.format(language=language)
    for i, message in enumerate(messages):
        if message.get("role") == "system":
            content = message.get("content")
            if not isinstance(content, str) or note in content:
                return messages
            return messages[:i] + [{**message, "content": content + "\n\n" + note}] + messages[i + 1 :]
    return [{"role": "system", "content": note}] + list(messages)


def with_response_language(method):
    @functools.wraps(method)
    def wrapper(self, messages, *args, **kwargs):
        return method(self, add_language_instruction(messages), *args, **kwargs)

    return wrapper
