import sys

sys.path.insert(0, "src")

from recipecli import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
    Recipe,
    CookingPipeline,
)

print("Все импорты выполнены успешно!")

ingredients = ["tomato", "potato"]

slicer = create_slicer(5)
marinator = create_marinator("tomato_sauce")
heater = create_heater(180)

result = create_pipeline([slicer, marinator, heater])(ingredients)

print("Результат:", result)