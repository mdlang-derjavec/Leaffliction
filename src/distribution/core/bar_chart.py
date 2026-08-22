import matplotlib.pyplot as plt
from pathlib import Path


def plot_bar_chart(counts: dict[str, int], plant_name: str, output_dir: Path) -> None:
    """Generate bar chart of class distribution."""
    labels = list(counts.keys())
    values = list(counts.values())

    plt.figure()
    plt.bar(labels, values)
    plt.xticks(rotation=45, ha="right")
    plt.title(f"{plant_name} - Image count per class")
    plt.ylabel("Number of images")

    output_path = output_dir / f"{plant_name}_bar.png"
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
