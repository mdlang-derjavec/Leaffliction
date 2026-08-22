

def parse_config(raw_config):
    return {
        "dataset" : raw_config.get("dataset"),
        "data_dir" : raw_config.get("data_dir", "dataDir"),
        "output_dir": raw_config.get("output_dir", "outputDir"),
        "distribution_dir": raw_config.get("distribution_dir", "distributionDir"),
        "augmentation_dir": raw_config.get("augmentation_dir", "augmentationDir"),
        "transformation_dir": raw_config.get("transformation_dir", "transformationDir")

    }
