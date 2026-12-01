import pytest

from app import Figure


@pytest.fixture
def square_ten():
    return Figure("квадрат", 10)


@pytest.fixture(scope="module")
def shared_triangle():
    return Figure("трикутник", 6)


@pytest.mark.unit
@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figures(figure_type):
    fig = Figure(figure_type, 2)
    assert fig.type == figure_type


@pytest.mark.unit
def test_square_ten_properties(square_ten):
    assert square_ten.type == "квадрат"
    assert square_ten.get_figure_length() == 10
    assert square_ten.get_angles() == 4


def test_module_fixture_first(shared_triangle):
    assert shared_triangle.type == "трикутник"
    assert shared_triangle.get_figure_length() == 6


def test_module_fixture_second(shared_triangle):
    assert shared_triangle.get_angles() == 3


@pytest.mark.parametrize("bad_type", ["коло", "ромб", "", None, 123])
def test_invalid_figure_types(bad_type):
    with pytest.raises(ValueError):
        Figure(bad_type, 5)


@pytest.mark.parametrize("bad_length", [0, -1, -10.5, "5", None, True])
def test_invalid_lengths(bad_length):
    with pytest.raises(ValueError):
        Figure("квадрат", bad_length)


# Для перевірки завдання з pytest -x --tb=short розкоментуй цей тест:
# def test_broken_example():
#     fig = Figure("квадрат", 5)
#     assert fig.get_angles() == 999