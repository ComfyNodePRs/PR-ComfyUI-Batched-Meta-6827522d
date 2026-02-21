"""
ComfyUI-Batched-Meta
====================
A collection of batch-processing utility nodes for ComfyUI.
These nodes read structured JSON data and output parameters one entry at a time,
driven by a seed value, making them ideal for automated batch workflows.

Repository: https://github.com/MushroomFleet/ComfyUI-Batched-Meta
"""

from .DJZ_batch_illustrator import NODE_CLASS_MAPPINGS as ILLUSTRATOR_MAPPINGS
from .DJZ_batch_illustrator import NODE_DISPLAY_NAME_MAPPINGS as ILLUSTRATOR_DISPLAY

# Aggregate all node mappings
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

NODE_CLASS_MAPPINGS.update(ILLUSTRATOR_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(ILLUSTRATOR_DISPLAY)

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
