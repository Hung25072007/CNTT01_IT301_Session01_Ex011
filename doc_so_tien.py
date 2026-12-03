DIGITS = "0123456789"

def digits_value(digits):
    if digits == "":
        return None

    if len(digits) == 1:
        if digits in DIGITS:
            return DIGITS.index(digits)
        return None

    last_digit = digits[-1]
    if last_digit not in DIGITS:
        return None

    previous_value = digits_value(digits[:-1])

    if previous_value is None:
        return None

    return previous_value * 10 + DIGITS.index(last_digit)


def parse_amount(text):
    if not isinstance(text, str):
        return None

    text = text.strip()

    if text == "":
        return None
        
    if text.endswith("đ"):
        text = text[:-1].strip()

    if text == "":
        return None

    if "." in text:
        groups = text.split(".")

        if len(groups[0]) < 1 or len(groups[0]) > 3:
            return None

        for group in groups:
            if len(group) != 3 and group != groups[0]:
                return None

            if group == "":
                return None

            for char in group:
                if char not in DIGITS:
                    return None

        digits = "".join(groups)

    else:
        digits = text

        for char in digits:
            if char not in DIGITS:
                return None

    return digits_value(digits)


def total_amounts(texts):
    if len(texts) == 0:
        return (0, 0)

    amount = parse_amount(texts[0])
    remaining_total, remaining_invalid = total_amounts(texts[1:])

    if amount is None:
        return (remaining_total, remaining_invalid + 1)

    return (remaining_total + amount, remaining_invalid)
