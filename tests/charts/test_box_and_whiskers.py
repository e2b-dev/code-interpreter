import pytest

code = """
import matplotlib.pyplot as plt
import numpy as np

# Sample data
data = {
    'Class A': [85, 90, 78, 92, 88],
    'Class B': [95, 89, 76, 91, 84, 87],
    'Class C': [75, 82, 88, 79, 86]
}

# Create figure and axis
fig, ax = plt.subplots(figsize=(10, 6))

# Customize plot
ax.set_title('Exam Scores Distribution')
ax.set_xlabel('Class')
ax.set_ylabel('Score')

# Set custom colors
ax.boxplot(data.values(), tick_labels=data.keys(), patch_artist=True)

# Add legend
ax.legend()

# Adjust layout and show plot
plt.tight_layout()
plt.show()
"""


def test_box_and_whiskers(run_chart):
    chart = run_chart(code)

    assert chart["type"] == "box_and_whisker"
    assert chart["title"] == "Exam Scores Distribution"

    assert chart["x_label"] == "Class"
    assert chart["y_label"] == "Score"

    assert chart["x_unit"] is None
    assert chart["y_unit"] is None

    bars = chart["elements"]
    assert len(bars) == 3

    assert [bar["outliers"] for bar in bars] == [[], [76], []]
    assert [bar["min"] for bar in bars] == [78, 84, 75]
    assert [bar["first_quartile"] for bar in bars] == [85, 84.75, 79]
    assert [bar["median"] for bar in bars] == [88, 88, 82]
    assert [bar["third_quartile"] for bar in bars] == [90, 90.5, 86]
    assert [bar["max"] for bar in bars] == [92, 95, 88]
    assert [bar["label"] for bar in bars] == ["Class A", "Class B", "Class C"]


@pytest.mark.parametrize("orientation", ["vertical", "horizontal"])
@pytest.mark.parametrize(
    "extra, outliers",
    [
        ([], []),
        ([100], [100]),
        ([100, 200], [100, 200]),
        ([100, 200, 300], [100, 200, 300]),
        ([-100, 100], [-100, 100]),
        ([100, 100], [100, 100]),
    ],
)
def test_box_and_whiskers_outliers(run_chart, orientation, extra, outliers):
    chart = run_chart(
        f"""
        import matplotlib.pyplot as plt

        data = [list(range(1, 21)) + {extra}, [1, 2, 3, 4, 5]]
        plt.boxplot(data, orientation="{orientation}", patch_artist=True)
        plt.show()
        """
    )

    assert chart["type"] == "box_and_whisker"
    assert [box["outliers"] for box in chart["elements"]] == [outliers, []]
    assert [box["min"] for box in chart["elements"]] == [1, 1]
    assert [box["max"] for box in chart["elements"]] == [20, 5]


@pytest.mark.parametrize("orientation", ["vertical", "horizontal"])
def test_box_and_whiskers_ignores_means_inside_whiskers(run_chart, orientation):
    chart = run_chart(
        f"""
        import matplotlib.pyplot as plt

        data = [list(range(1, 21)) + [-100, 100], [1, 2, 3, 4, 5]]
        plt.boxplot(
            data, orientation="{orientation}", showmeans=True, patch_artist=True
        )
        plt.show()
        """
    )

    assert [box["outliers"] for box in chart["elements"]] == [[-100, 100], []]


def test_box_and_whiskers_ignores_points_plotted_over_boxes(run_chart):
    chart = run_chart(
        """
        import matplotlib.pyplot as plt

        first = list(range(1, 21)) + [100, 200]
        second = [1, 2, 3, 4, 5]
        plt.boxplot([first, second], patch_artist=True)
        plt.plot([1] * len(first), first, "o")
        plt.plot([2] * len(second), second, "o")
        plt.show()
        """
    )

    assert [box["outliers"] for box in chart["elements"]] == [[100, 200], []]


@pytest.mark.parametrize("extra, outliers", [([], []), ([100, 200], [100, 200])])
def test_box_and_whiskers_whiskers_with_markers_only(run_chart, extra, outliers):
    chart = run_chart(
        f"""
        import matplotlib.pyplot as plt

        data = [list(range(1, 21)) + {extra}, [1, 2, 3, 4, 5]]
        whiskerprops = {{"linestyle": "None", "marker": "_"}}
        plt.boxplot(data, whiskerprops=whiskerprops, patch_artist=True)
        plt.show()
        """
    )

    assert [box["min"] for box in chart["elements"]] == [1, 1]
    assert [box["max"] for box in chart["elements"]] == [20, 5]
    assert [box["outliers"] for box in chart["elements"]] == [outliers, []]


@pytest.mark.parametrize("extra", [[100], [100, 200]])
def test_box_and_whiskers_outliers_with_custom_marker(run_chart, extra):
    chart = run_chart(
        f"""
        import matplotlib.pyplot as plt
        import numpy as np

        data = [list(range(1, 21)) + {extra}, [1, 2, 3, 4, 5]]
        flierprops = {{"marker": np.array([[0, 0], [1, 0], [0, 1]])}}
        plt.boxplot(data, flierprops=flierprops, patch_artist=True)
        plt.show()
        """
    )

    assert [box["outliers"] for box in chart["elements"]] == [extra, []]


def test_box_and_whiskers_outlier_close_to_whisker(run_chart):
    chart = run_chart(
        """
        import matplotlib.pyplot as plt

        data = [list(range(1, 21)) + [32.5, 32.5000001], [1, 2, 3, 4, 5]]
        plt.boxplot(data, patch_artist=True)
        plt.show()
        """
    )

    assert [box["max"] for box in chart["elements"]] == [32.5, 5]
    assert [box["outliers"] for box in chart["elements"]] == [[32.5], []]


def test_box_and_whiskers_keeps_data_with_missing_point_plotted_over_box(run_chart):
    chart = run_chart(
        """
        import matplotlib.pyplot as plt

        plt.boxplot([list(range(1, 21)), [1, 2, 3, 4, 5]], patch_artist=True)
        plt.plot([1], [float("nan")], "o")
        plt.show()
        """
    )

    assert [box["min"] for box in chart["elements"]] == [1, 1]
    assert [box["max"] for box in chart["elements"]] == [20, 5]


def test_box_and_whiskers_ignores_points_with_missing_value(run_chart):
    chart = run_chart(
        """
        import matplotlib.pyplot as plt

        plt.boxplot([list(range(1, 21)), [1, 2, 3, 4, 5]], patch_artist=True)
        plt.plot([1] * 3, [float("nan"), 100, 200], "o")
        plt.show()
        """
    )

    assert [box["outliers"] for box in chart["elements"]] == [[], []]
