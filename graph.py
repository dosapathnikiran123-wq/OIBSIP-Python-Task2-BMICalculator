import matplotlib.pyplot as plt
from database import get_history


def show_graph(name):
    data = get_history(name)

    if len(data) == 0:
        return False

    dates = [row[0] for row in data]
    bmi = [row[1] for row in data]

    plt.figure(figsize=(8, 4))
    plt.plot(dates, bmi, marker="o")

    plt.title(f"{name}'s BMI Trend")
    plt.xlabel("Date")
    plt.ylabel("BMI")

    plt.xticks(rotation=30)
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    return True