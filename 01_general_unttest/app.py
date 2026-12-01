VOWELS = set("aeiouyаеєиіїоуюяAEIOUYАЕЄИІЇОУЮЯ")


def validate_positive_number(value: int | float) -> int | float:
    assert isinstance(value, (int, float)) and not isinstance(value, bool), "Значення має бути числом!"
    if value <= 0:
        raise ValueError("Число має бути більшим за нуль!")
    return value


def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Очікується рядок")
    return sum(1 for char in text if char in VOWELS)


class Figure:
    ANGLES_BY_TYPE = {
        "трикутник": 3,
        "квадрат": 4,
        "прямокутник": 4,
    }

    def __init__(self, figure_type: str, length: float):
        if not isinstance(length, (int, float)) or isinstance(length, bool) or length <= 0:
            raise ValueError("Довжина має бути додатним числом")
        if figure_type not in self.ANGLES_BY_TYPE:
            raise ValueError(f"Невідомий тип фігури: {figure_type}")
        self.figure_type = figure_type
        self.length = length

    def get_figure_type(self) -> str:
        return self.figure_type

    def get_figure_length(self) -> float:
        return self.length

    def get_angles(self) -> int:
        return self.ANGLES_BY_TYPE[self.figure_type]


def read_positive_int() -> int:
    raw = input("Введіть додатне ціле число: ")
    value = int(raw)
    if value <= 0:
        raise ValueError("Число має бути більшим за нуль")
    return value