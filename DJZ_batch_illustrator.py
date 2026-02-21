"""
DJZ_batch_illustrator.py - ComfyUI Custom Node
Reads a JSON file from the node's directory and outputs batch illustration
parameters (filename, prompt, width, height) indexed by seed value.

JSON format expected:
[
    {
        "filename": "image_001",
        "prompt": "a beautiful landscape",
        "width": 512,
        "height": 768
    },
    ...
]
"""

import os
import json
import glob


# Directory where this node lives - JSON files should be placed here
NODE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_SUBDIR = os.path.join(NODE_DIR, "batch_illustrator_data")


def get_json_files():
    """Scan the data subdirectory for available JSON files."""
    os.makedirs(JSON_SUBDIR, exist_ok=True)
    files = glob.glob(os.path.join(JSON_SUBDIR, "*.json"))
    # Return just filenames relative to the subdir for the dropdown
    names = [os.path.basename(f) for f in files]
    return names if names else ["[No JSON files found]"]


class DJZ_batch_illustrator:
    """
    Batch Illustrator Node
    ----------------------
    Loads a JSON file containing an array of illustration entries.
    Uses the seed value (modulo entry count) to select which entry to output,
    enabling incremental stepping through the batch by incrementing the seed.

    Each JSON entry must contain:
        filename (str)  - output filename stem
        prompt   (str)  - image generation prompt
        width    (int)  - image width in pixels
        height   (int)  - image height in pixels
    """

    # Cache loaded JSON data to avoid repeated disk reads
    _cache: dict = {}

    @classmethod
    def INPUT_TYPES(cls):
        json_files = get_json_files()
        return {
            "required": {
                "json_file": (json_files, {
                    "default": json_files[0]
                }),
                "seed": ("INT", {
                    "default": 0,
                    "min": 0,
                    "max": 0xFFFFFFFFFFFFFFFF,
                    "step": 1,
                    "display": "number"
                }),
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "INT", "INT")
    RETURN_NAMES = ("filename", "prompt", "width", "height")
    FUNCTION = "load_entry"
    CATEGORY = "DJZ/Batch"
    OUTPUT_NODE = False

    def load_entry(self, json_file: str, seed: int):
        # Build full path
        json_path = os.path.join(JSON_SUBDIR, json_file)

        # Load and cache
        if json_path not in self.__class__._cache:
            if not os.path.isfile(json_path):
                raise FileNotFoundError(
                    f"DJZ_batch_illustrator: JSON file not found: {json_path}\n"
                    f"Place your JSON files in: {JSON_SUBDIR}"
                )
            with open(json_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list) or len(data) == 0:
                raise ValueError(
                    "DJZ_batch_illustrator: JSON must be a non-empty array of entry objects."
                )
            self.__class__._cache[json_path] = data

        entries = self.__class__._cache[json_path]
        total = len(entries)

        # Map seed to entry index (wraps around)
        index = seed % total
        entry = entries[index]

        # Validate required keys
        required_keys = {"filename", "prompt", "width", "height"}
        missing = required_keys - set(entry.keys())
        if missing:
            raise KeyError(
                f"DJZ_batch_illustrator: Entry {index} is missing keys: {missing}"
            )

        filename = str(entry["filename"])
        prompt   = str(entry["prompt"])
        width    = int(entry["width"])
        height   = int(entry["height"])

        print(
            f"[DJZ_batch_illustrator] Entry {index + 1}/{total} | "
            f"File: {filename} | Size: {width}x{height}"
        )

        return (filename, prompt, width, height)

    @classmethod
    def IS_CHANGED(cls, json_file: str, seed: int):
        """Force re-evaluation whenever seed or file changes."""
        return f"{json_file}_{seed}"


# ── Registration ────────────────────────────────────────────────────────────

NODE_CLASS_MAPPINGS = {
    "DJZ_batch_illustrator": DJZ_batch_illustrator
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "DJZ_batch_illustrator": "DJZ Batch Illustrator 📋"
}
