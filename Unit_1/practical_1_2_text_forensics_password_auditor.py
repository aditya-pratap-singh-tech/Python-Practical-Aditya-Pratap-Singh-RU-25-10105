# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 1
# Question Number: 1.2

"""Text Forensics & Password Policy Auditor."""

PUNCTUATION = ".,!?;:\"'()[]{}"


def count_sentences(paragraph: str) -> int:
    """Count non-empty sentences delimited by '.', '!', or '?'."""
    normalized = paragraph.replace("!", ".").replace("?", ".")
    parts = [segment.strip() for segment in normalized.split(".") if segment.strip()]
    return len(parts)


def analyze_characters(text: str) -> dict[str, int]:
    """Return a breakdown of uppercase, lowercase, digits, spaces, and symbols."""
    breakdown = {
        "uppercase": 0,
        "lowercase": 0,
        "digits": 0,
        "spaces": 0,
        "symbols": 0,
    }
    for ch in text:
        if ch.isupper():
            breakdown["uppercase"] += 1
        elif ch.islower():
            breakdown["lowercase"] += 1
        elif ch.isdigit():
            breakdown["digits"] += 1
        elif ch.isspace():
            breakdown["spaces"] += 1
        else:
            breakdown["symbols"] += 1
    return breakdown


def extract_word_forensics(paragraph: str) -> tuple[list[str], list[str], list[str]]:
    """Return cleaned words, palindrome words (len >= 2), and sliced reversed words."""
    raw_tokens = paragraph.split()
    cleaned_words: list[str] = []
    palindromes: list[str] = []
    reversed_words: list[str] = []

    for token in raw_tokens:
        clean = token.strip(PUNCTUATION)
        if not clean:
            continue
        cleaned_words.append(clean)
        reversed_words.append(clean[::-1])
        lowered = clean.lower()
        if len(lowered) >= 2 and lowered.isalpha() and lowered == lowered[::-1]:
            palindromes.append(clean)

    return cleaned_words, palindromes, reversed_words


def mask_sensitive_tokens(paragraph: str) -> str:
    """Mask email addresses and phone-like digit tokens using string slicing."""
    masked_tokens: list[str] = []
    for token in paragraph.split():
        prefix = ""
        suffix = ""
        core = token

        while core and core[0] in PUNCTUATION:
            prefix += core[0]
            core = core[1:]
        while core and core[-1] in PUNCTUATION:
            suffix = core[-1] + suffix
            core = core[:-1]

        if "@" in core and "." in core.split("@", 1)[1]:
            local, domain = core.split("@", 1)
            visible = local[:2] if len(local) > 2 else local[:1]
            masked_local = visible + ("*" * max(len(local) - len(visible), 2))
            masked_core = f"{masked_local}@{domain}"
        else:
            digits_only = "".join(ch for ch in core if ch.isdigit())
            if len(digits_only) >= 7 and core.replace("-", "").replace("+", "").isdigit():
                masked_core = ("*" * (len(core) - 4)) + core[-4:]
            else:
                masked_core = core

        masked_tokens.append(f"{prefix}{masked_core}{suffix}")
    return " ".join(masked_tokens)


def audit_password(password: str) -> tuple[int, str, list[tuple[str, bool]]]:
    """Evaluate password against 5 policy rules and return score, rating, and rule results."""
    rules: list[tuple[str, bool]] = [
        ("Length >= 10 characters", len(password) >= 10),
        (
            "Mixed case (upper & lower)",
            any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
        ),
        ("Contains at least one digit", any(ch.isdigit() for ch in password)),
        (
            "Contains at least one symbol",
            any(not ch.isalnum() and not ch.isspace() for ch in password),
        ),
        ("Contains no whitespace", not any(ch.isspace() for ch in password) and len(password) > 0),
    ]
    score = sum(1 for _, passed in rules if passed)
    ratings = {
        0: "Critical (0/5)",
        1: "Very Weak (1/5)",
        2: "Weak (2/5)",
        3: "Moderate (3/5)",
        4: "Good (4/5)",
        5: "Strong (5/5)",
    }
    return score, ratings[score], rules


def main() -> None:
    """Run the interactive text forensics and password policy auditor."""
    print("=== Text Forensics & Password Policy Auditor ===")
    paragraph = input("Enter a multi-word paragraph:\n> ").strip()
    password = input("Enter a candidate password to audit:\n> ")

    if not paragraph:
        print("No paragraph entered. Exiting.")
        return

    words, palindromes, reversed_words = extract_word_forensics(paragraph)
    sentence_count = count_sentences(paragraph)
    char_stats = analyze_characters(paragraph)
    masked_preview = mask_sensitive_tokens(paragraph)
    score, rating, rule_checks = audit_password(password)

    print("\n--- Text Forensics Report ---")
    print(f"Word Count       : {len(words)}")
    print(f"Sentence Count   : {sentence_count}")
    print(
        "Char Breakdown   : "
        f"Upper={char_stats['uppercase']}, Lower={char_stats['lowercase']}, "
        f"Digits={char_stats['digits']}, Symbols={char_stats['symbols']}, "
        f"Spaces={char_stats['spaces']}"
    )
    print(f"Palindrome Words : {palindromes if palindromes else 'None found'}")
    print(f"Reversed Words   : {' '.join(reversed_words)}")
    print(f"Masked Preview   : {masked_preview}")

    print("\n--- Password Policy Audit ---")
    for rule_name, passed in rule_checks:
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {rule_name}")
    print(f"Strength Score   : {score}/5 -> {rating}")


if __name__ == "__main__":
    main()
