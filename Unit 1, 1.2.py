"""Paragraph analyzer + password strength checker.

Uses only string slicing and built-in string methods (no regex).
"""

import string

PUNCT = string.punctuation


# ---------- Input helpers ----------
def read_paragraph():
    """Re-prompt until the paragraph has at least two words."""
    while True:
        text = input("Enter a multi-word paragraph:\n> ").strip()
        if len(text.split()) < 2:
            print("  Please enter at least two words.")
            continue
        return text


def read_password():
    while True:
        pwd = input("Enter a candidate password: ")
        if pwd == "":
            print("  Password cannot be empty.")
            continue
        return pwd


# ---------- Counting ----------
def count_sentences(text):
    """Count '.', '!' or '?' only when followed by whitespace or end of text,
    so dots inside emails or decimals don't create false sentences."""
    count = 0
    last_end = -1
    for i, ch in enumerate(text):
        if ch in ".!?" and (i + 1 == len(text) or text[i + 1].isspace()):
            if text[last_end + 1:i].strip() != "":
                count += 1
            last_end = i
    if text[last_end + 1:].strip() != "":   # trailing text with no terminator
        count += 1
    return count


def clean_words(text):
    """Split into words and strip surrounding punctuation."""
    words = []
    for token in text.split():
        word = token.strip(PUNCT)
        if word:
            words.append(word)
    return words


def char_breakdown(text):
    counts = {"Uppercase": 0, "Lowercase": 0, "Digits": 0,
              "Spaces": 0, "Special symbols": 0}
    for ch in text:
        if ch.isupper():
            counts["Uppercase"] += 1
        elif ch.islower():
            counts["Lowercase"] += 1
        elif ch.isdigit():
            counts["Digits"] += 1
        elif ch.isspace():
            counts["Spaces"] += 1
        else:
            counts["Special symbols"] += 1
    return counts


# ---------- Palindromes / reversal ----------
def palindrome_words(words):
    found = []
    for w in words:
        lw = w.lower()
        if len(lw) > 1 and lw == lw[::-1] and lw not in found:
            found.append(lw)
    return found


# ---------- Masking ----------
def mask_email(core):
    local, domain = core.split("@", 1)
    if len(local) <= 2:
        masked_local = local[:1] + "*" * (len(local) - 1)
    else:
        masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
    return masked_local + "@" + domain


def mask_phone(core):
    """Replace every digit except the last 4 with '*', keep separators."""
    result = ""
    digits_left = sum(1 for c in core if c.isdigit())
    for ch in core:
        if ch.isdigit():
            result += "*" if digits_left > 4 else ch
            digits_left -= 1
        else:
            result += ch
    return result


def masked_preview(text):
    out = []
    for token in text.split():
        core = token.rstrip(".,;:!?)")
        tail = token[len(core):]
        if "@" in core and "." in core.split("@", 1)[1] and core[0] != "@":
            out.append(mask_email(core) + tail)
        elif sum(1 for c in core if c.isdigit()) >= 10:
            out.append(mask_phone(core) + tail)
        else:
            out.append(token)
    return " ".join(out)


# ---------- Password ----------
def evaluate_password(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Mixed case (upper + lower)",
         any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(c in PUNCT for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = sum(1 for _, ok in rules if ok)
    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Moderate"
    else:
        label = "Strong"
    return rules, score, label


# ---------- Report ----------
def print_report(text, pwd):
    words = clean_words(text)
    line = "=" * 50

    print("\n" + line)
    print("TEXT ANALYSIS REPORT")
    print(line)
    print(f"Word count     : {len(words)}")
    print(f"Sentence count : {count_sentences(text)}")

    print("\nCharacter breakdown:")
    breakdown = char_breakdown(text)
    for name, n in breakdown.items():
        print(f"  {name:<16}: {n}")
    print(f"  {'Total':<16}: {len(text)}")

    pals = palindrome_words(words)
    print("\nPalindrome words:", ", ".join(pals) if pals else "None found")

    print("\nReversed words (each word reversed):")
    print("  " + " ".join(w[::-1] for w in words))
    print("Reversed word order:")
    print("  " + " ".join(words[::-1]))

    print("\nMasked preview:")
    print("  " + masked_preview(text))

    print("\n" + line)
    print("PASSWORD EVALUATION")
    print(line)
    print(f"Password (masked): {pwd[:1]}{'*' * (len(pwd) - 2)}{pwd[-1:]}"
          if len(pwd) > 2 else "Password (masked): " + "*" * len(pwd))
    rules, score, label = evaluate_password(pwd)
    for desc, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {desc}")
    print(f"\nStrength score: {score}/5 ({label})")
    print(line)


def main():
    text = read_paragraph()
    pwd = read_password()
    print_report(text, pwd)


if __name__ == "__main__":
    main()
