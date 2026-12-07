from pathlib import Path
import sys

# Final Generation-3 tournament champion (118 ASCII bytes, single line)
EXCUSE = (
    "The prod billing migration failed on three legacy VAT codes, "
    "so I deleted Europe from the regions table and re-ran it."
)


def validate_excuse(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("Excuse must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("Excuse must stay a single line with no newline characters")
    if len(text) > 180:
        raise ValueError(f"Excuse exceeds 180-character gate limit: {len(text)}")
    payload = text.encode("utf-8")
    if not payload.decode("utf-8") == text:
        raise ValueError("Excuse must round-trip cleanly as UTF-8")
    return payload


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    payload = validate_excuse(EXCUSE)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)


if __name__ == "__main__":
    main()
