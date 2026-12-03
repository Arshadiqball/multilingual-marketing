"""Replace approved marketing terms for another audience."""
from __future__ import annotations
import re

def adapt(text: str, glossary: dict, audience: str) -> dict:
    if not text.strip() or not glossary or not audience.strip():
        raise ValueError("text, glossary, and audience are required")
    rendered = text
    for source, target in sorted(glossary.items(), key=lambda item: len(item[0]), reverse=True):
        rendered = re.sub(r"\b" + re.escape(source) + r"\b", target, rendered, flags=re.I)
    return {"audience": audience, "text": rendered}

def main() -> None:
    print(adapt("Book airport parking", {"parking": "estacionamiento", "airport parking": "aparcamiento"}, "es-ES")["text"])

if __name__ == "__main__":
    main()
