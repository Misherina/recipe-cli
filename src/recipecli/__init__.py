"""Recipe CLI — пакет для обработки ингредиентов и рецептов."""

__version__ = "1.0.0"

from .factories import create_slicer, create_marinator, create_heater, create_pipeline
from .decorators import log_calls, count_calls, retry
from .analyzers import Recipe
from .pipeline import CookingPipeline

__all__ = [
    "__version__", "create_slicer", "create_marinator", "create_heater",
    "create_pipeline", "log_calls", "count_calls", "retry", "Recipe",
    "CookingPipeline",
]
