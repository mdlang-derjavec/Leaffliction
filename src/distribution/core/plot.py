from pathlib import Path
from dataset import _prepare_output_dir
from .pie import plot_pie_chart
from .bar_chart import plot_bar_chart

def generate_distribution(
    plant_dir: Path | str,
    distribution_dir: str,
    all_counts
) -> None:
    """Compute stats and generate charts for a plant folder."""
    plant_dir = Path(plant_dir)

    if not plant_dir.exists():
        raise FileNotFoundError(f"Plant directory not found: {plant_dir}")

    # all_counts = count_images_by_class(plant_dir)

    if not all_counts:
        raise ValueError(f"No images found in {plant_dir}")

    plant_name = plant_dir.name
    counts = all_counts.get(plant_name)

    if not counts:
        raise ValueError(f"No class images found for {plant_name}")

    output_dir = _prepare_output_dir(distribution_dir)

    plot_pie_chart(counts, plant_name, output_dir)
    plot_bar_chart(counts, plant_name, output_dir)
