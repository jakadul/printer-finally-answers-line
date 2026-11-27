"""Printer comeback emitter for the make.fun writing bounty.

Writes the office printer's one-line reply to entry.txt under MAKEFUN_OUTPUT_DIR
(or /output). The sealed gate accepts UTF-8 text of 1 to 240 characters that is
not only whitespace, so this refuses anything outside that range before writing.
"""

from os import environ, makedirs, path

# Winner of a 105-game proxy tournament (glm-5.3-flash:flex): fresh, log-based,
# passive-aggressive, printer's own voice.
COMEBACK = "According to my logs I have printed your resignation letter 3 times. Keep staring at me."
LINE_LIMIT = 240


def emit(text: str) -> int:
    """Write one validated line; return its character count."""
    body = text.strip()
    if not body:
        raise SystemExit("printer line is empty")
    if not 1 <= len(text) <= LINE_LIMIT:
        raise SystemExit(f"printer line is {len(text)} chars, allowed 1..{LINE_LIMIT}")
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(target_dir, exist_ok=True)
    with open(path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    return len(text)


if __name__ == "__main__":
    size = emit(COMEBACK)
    print(f"entry.txt written, {size} characters")