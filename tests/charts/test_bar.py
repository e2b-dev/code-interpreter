import pytest

code = """
import matplotlib.pyplot as plt

# Prepare data
authors = ['Author A', 'Author B', 'Author C', 'Author D']
sales = [100, 200, 300, 400]

# Create and customize the bar chart
plt.figure(figsize=(10, 6))
plt.bar(authors, sales, label='Books Sold', color='blue')
plt.xlabel('Authors')
plt.ylabel('Number of Books Sold')
plt.title('Book Sales by Authors')

# Display the chart
plt.tight_layout()
plt.show()
"""


def test_chart_bar(run_chart):
    chart = run_chart(code)

    assert chart["type"] == "bar"
    assert chart["title"] == "Book Sales by Authors"

    assert chart["x_label"] == "Authors"
    assert chart["y_label"] == "Number of Books Sold"

    assert chart["x_unit"] is None
    assert chart["y_unit"] is None

    bars = chart["elements"]
    assert len(bars) == 4

    assert [bar["value"] for bar in bars] == [100, 200, 300, 400]
    assert [bar["label"] for bar in bars] == [
        "Author A",
        "Author B",
        "Author C",
        "Author D",
    ]
    assert [bar["group"] for bar in bars] == ["Books Sold"] * 4


@pytest.mark.parametrize("series_count", [1, 2, 3, 4])
@pytest.mark.parametrize(
    "kind, xlabel, ylabel",
    [("bar", "Fruit", "Count (items)"), ("barh", "Count (items)", "Fruit")],
    ids=["bar", "barh"],
)
def test_bar_axes_and_values(run_chart, kind, xlabel, ylabel, series_count):
    series = [[3, 7], [4, 8], [5, 2], [6, 1]][:series_count]
    chart = run_chart(f"""
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
for values in {series!r}:
    ax.{kind}(["a", "b"], values)
ax.set_xlabel({xlabel!r})
ax.set_ylabel({ylabel!r})
plt.show()
""")

    assert chart["x_label"] == "Fruit"
    assert chart["y_label"] == "Count (items)"
    assert chart["x_unit"] is None
    assert chart["y_unit"] == "items"

    bars = chart["elements"]
    assert [bar["label"] for bar in bars] == ["a", "b"] * series_count
    assert [bar["value"] for bar in bars] == [v for values in series for v in values]
