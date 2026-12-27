from matplotlib.lines import Line2D


def is_grid_line(line: Line2D) -> bool:
    # A plot can have the same endpoints as axhline or axvline. Only the
    # latter mix axes coordinates with data coordinates.
    if line.axes is not None and line.get_transform() is line.axes.transData:
        return False

    x_data = line.get_xdata()
    if len(x_data) != 2:
        return False

    y_data = line.get_ydata()
    if len(y_data) != 2:
        return False

    if x_data[0] == x_data[1] or y_data[0] == y_data[1]:
        return True

    return False
