import html
import re

_HTML_TAG_PATTERN = re.compile(r"<[^>]*>")
_NUMERIC_ENTITY_PATTERN = re.compile(r"(?<!&)(#\d+;)")
_URL_PATTERN = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)
_SPECIAL_CHARACTER_PATTERN = re.compile(r"[^a-z0-9'\s]")
_WHITESPACE_PATTERN = re.compile(r"\s+")


def clean_text(text: str) -> str:
    """Lowercase text and clean HTML, URLs, special characters, and whitespace."""
    text = html.unescape(text)
    text = _NUMERIC_ENTITY_PATTERN.sub(r"&\1", text)
    text = html.unescape(text)
    text = _HTML_TAG_PATTERN.sub(" ", text)
    text = _URL_PATTERN.sub(" ", text)
    text = text.lower()
    text = re.sub(r"\s+'", "'", text)
    text = _SPECIAL_CHARACTER_PATTERN.sub(" ", text)
    return _WHITESPACE_PATTERN.sub(" ", text).strip()
