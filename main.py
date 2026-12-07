from pathlib import Path
import sys

# Generation-1 round-robin leader (to be refined after Generation-2 shootout)
EXCUSE = (
    "I hardcoded Redis to serve Tuesday's cart to every shopper because "
    "your dashboard measures hit rate, not whether anyone owns the groceries."
)


def validate_excuse(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("Excuse must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("Excuse must stay a single line with no newline characters")
    if len(text) > 180:
        raise ValueError(f"Excuse exceeds 180-character gate limit: {len(text)}")
    return text.encode("utf-8")


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    payload = validate_excuse(EXCUSE)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)


if __name__ == "__main__":
    main()
