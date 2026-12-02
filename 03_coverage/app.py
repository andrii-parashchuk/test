def get_angles(sides: int) -> list[int]:
    if sides == 3:
        return [60, 60, 60]
    if sides == 4:
        return [90, 90, 90, 90]
    raise ValueError("Unsupported number of sides")


def get_rectangle_angles() -> list[int]:
    return [90, 90, 90, 90]


def main() -> None:  # pragma: no cover
    print(get_angles(3))


if __name__ == "__main__":  # pragma: no cover
    main()