
import json
from pathlib import Path


def convert_map(input_path: str, output_path: str):
    with open(input_path, "r", encoding="utf-8") as file:
        tiled_map = json.load(file)

    # Знаходимо tile layer
    layer = next(
        layer for layer in tiled_map["layers"]
        if layer["type"] == "tilelayer"
    )

    # Отримуємо чанки
    chunks = layer.get("chunks")

    if chunks:
        # Знаходимо межі всіх чанків
        min_x = min(c["x"] for c in chunks)
        min_y = min(c["y"] for c in chunks)
        max_x = max(c["x"] + c["width"] for c in chunks)
        max_y = max(c["y"] + c["height"] for c in chunks)

        width = max_x - min_x
        height = max_y - min_y

        # Створюємо порожню карту
        map_data = [
            [0 for _ in range(width)]
            for _ in range(height)
        ]

        # Розкладаємо чанки по карті
        for chunk in chunks:
            for y in range(chunk["height"]):
                for x in range(chunk["width"]):
                    value = chunk["data"][y * chunk["width"] + x]

                    map_x = chunk["x"] - min_x + x
                    map_y = chunk["y"] - min_y + y

                    map_data[map_y][map_x] = value

    else:
        # Звичайна (не infinite) карта
        width = layer["width"]
        height = layer["height"]
        data = layer["data"]

        map_data = [
            data[y * width:(y + 1) * width]
            for y in range(height)
        ]

    # Експортуємо у Python
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("map = [\n")

        for row in map_data:
            file.write(f"    {row},\n")

        file.write("]\n")

    print(f"Map exported: {width}x{height}")


if __name__ == "__main__":
    convert_map("map.tmj", "world/map.py")
