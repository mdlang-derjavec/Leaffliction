import matplotlib.pyplot as plt
from pathlib import Path


def plot_pie_chart(counts: dict[str, int], plant_name: str, output_dir: Path) -> None:
    """Generate pie chart of class distribution."""
    labels = list(counts.keys())
    sizes = list(counts.values())

    plt.figure()
    plt.pie(sizes, labels=labels, autopct="%1.1f%%")
    plt.title(f"{plant_name} - Class distribution")

    output_path = output_dir / f"{plant_name}_pie.png"
    plt.savefig(output_path)
    plt.close()
