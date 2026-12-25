"""Stage 1 check: can Qwen do the four things this project needs?

Run from the ai folder:  python -m app.try_qwen
"""

import sys
import time

from langchain_core.tools import tool
from pydantic import BaseModel

from app.config import settings
from app.errors import error_code
from app.llm import get_chat_model

HELP = {
    "OLLAMA_OFF": "Ollama is not running. Start the Ollama app and try again.",
    "MODEL_MISSING": f"Model not downloaded. Run: ollama pull {settings.chat_model}",
    "MODEL_TIMEOUT": "The model took too long. Try a smaller one in .env.",
    "MODEL_ERROR": "The model call failed.",
}


class Advice(BaseModel):
    """The JSON shape we ask the model to fill in."""

    first_step: str
    is_urgent: bool


@tool
def get_bank_contact(bank: str) -> str:
    """Look up the official contact details of a bank."""
    return "TO CHECK"


def show(title: str, message, started: float) -> None:
    tokens = message.usage_metadata or {}
    print(f"\n--- {title}")
    print(message.content or message.tool_calls)
    print(
        f"[{time.perf_counter() - started:.1f} s, "
        f"{tokens.get('input_tokens', 0)} tokens in, "
        f"{tokens.get('output_tokens', 0)} tokens out]"
    )


def main() -> int:
    # Windows terminals need this to print Urdu.
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Model: {settings.chat_model}")
    model = get_chat_model()

    try:
        started = time.perf_counter()
        reply = model.invoke("In one short sentence, what is a bank complaint number?")
        show("English", reply, started)

        started = time.perf_counter()
        reply = model.invoke("ایک مختصر جملے میں بتائیں کہ بینک کا شکایت نمبر کیا ہوتا ہے؟")
        show("Urdu", reply, started)

        started = time.perf_counter()
        json_model = model.with_structured_output(
            Advice, method="json_schema", include_raw=True
        )
        result = json_model.invoke("My bank card was stolen. What should I do first?")
        show("JSON", result["raw"], started)
        json_ok = result["parsed"] is not None

        started = time.perf_counter()
        tool_model = model.bind_tools([get_bank_contact])
        reply = tool_model.invoke("Find the contact details for Example Bank.")
        show("Tool call", reply, started)
        tool_ok = any(call["name"] == "get_bank_contact" for call in reply.tool_calls)
    except Exception as error:
        code = error_code(error)
        print(f"\n{code}: {HELP[code]}")
        return 1

    print(f"\nJSON matches the shape: {'yes' if json_ok else 'NO'}")
    print(f"Right tool chosen:      {'yes' if tool_ok else 'NO'}")
    return 0 if json_ok and tool_ok else 1


if __name__ == "__main__":
    sys.exit(main())
