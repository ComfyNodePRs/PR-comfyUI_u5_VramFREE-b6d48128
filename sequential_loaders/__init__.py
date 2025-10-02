"""
Sequential Loaders Module
Completely independent add-on module
No external dependencies - ComfyUI standard functionality only
"""

from .base import SequentialLoaderBase
from .safetensors import (
    SequentialCheckpointLoader,
    SequentialLoRALoader,
    SequentialCLIPLoaderSimple,
    SequentialVAELoaderSimple,
)

__all__ = [
    "SequentialLoaderBase",
    "SequentialCheckpointLoader",
    "SequentialLoRALoader",
    "SequentialCLIPLoaderSimple",
    "SequentialVAELoaderSimple",
]