def test_grid_lines_are_not_chart_elements(run_chart):
    chart = run_chart(
        """
        import matplotlib.pyplot as plt

        plt.figure(figsize=(10, 6))
        plt.plot([1, 2], [2, 3], label='two points')
        plt.plot([1, 2, 3, 4], [2, 2, 2, 2], label='flat')
        plt.axhline(2.5)
        plt.axvline(1.5)
        plt.grid(True)
        plt.show()
        """
    )

    assert chart["type"] == "line"
    assert [line["label"] for line in chart["elements"]] == ["two points", "flat"]


def test_two_point_series_are_not_grid_lines(run_chart):
    chart = run_chart(
        """
        import matplotlib.pyplot as plt

        plt.plot([0, 1], [2, 2], label='horizontal')
        plt.plot([3, 3], [0, 1], label='vertical')
        plt.axhline(2)
        plt.axvline(3)
        plt.show()
        """
    )

    assert chart["type"] == "line"
    assert chart["elements"] == [
        {"label": "horizontal", "points": [[0, 2], [1, 2]]},
        {"label": "vertical", "points": [[3, 0], [3, 1]]},
    ]
