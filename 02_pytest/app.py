class Figure:
    FIGURES = ("трикутник", "квадрат", "прямокутник")
    ANGLES_BY_TYPE = {
        "трикутник": 3,
        "квадрат": 4,
        "прямокутник": 4,
    }

    def __init__(self, figure_type: str, length: float):
        if figure_type not in self.FIGURES:
            raise ValueError(f"Невідомий тип фігури: {figure_type}")
        if not isinstance(length, (int, float)) or isinstance(length, bool) or length <= 0:
            raise ValueError("Довжина має бути додатним числом")
        self.type = figure_type
        self.length = length

    def get_figure_length(self) -> float:
        return self.length

    def get_angles(self) -> int:
        return self.ANGLES_BY_TYPE[self.type]