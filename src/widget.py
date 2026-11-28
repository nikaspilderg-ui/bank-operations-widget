from src.masks import get_mask_card_number, get_mask_account


def mask_account_card(card_or_account: str) -> str:
    name, number = card_or_account.rsplit(" ", 1)

    if name == "Счет":
        return name + " " + get_mask_account(number)
    else:
        return name + " " + get_mask_card_number(number)


def get_date(date: str) -> str:
    return f"{date[8:10]}.{date[5:7]}.{date[:4]}"


