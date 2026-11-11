from math import floor, sqrt


class ResolutionFromImage:
    CATEGORY = "image"
    DESCRIPTION = "Calculate a target width and height from an image's aspect ratio."
    FUNCTION = "calculate"
    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "megapixels": (
                    "FLOAT",
                    {
                        "display_name": "Megapixels",
                        "default": 1.0,
                        "min": 0.01,
                        "max": 16.0,
                        "step": 0.01,
                        "display": "slider",
                        "tooltip": "Target pixel count in millions.",
                    },
                ),
                "multiple_of": (
                    "INT",
                    {
                        "display_name": "Multiple of",
                        "default": 32,
                        "min": 1,
                        "max": 256,
                        "step": 1,
                        "display": "slider",
                        "tooltip": "Round each dimension to a positive multiple of this value.",
                    },
                ),
            }
        }

    def calculate(self, image, megapixels, multiple_of):
        _, source_height, source_width, _ = image.shape
        scale = sqrt(megapixels * 1_000_000 / (source_width * source_height))

        width_steps = max(1, floor(source_width * scale / multiple_of + 0.5))
        height_steps = max(1, floor(source_height * scale / multiple_of + 0.5))
        return width_steps * multiple_of, height_steps * multiple_of


NODE_CLASS_MAPPINGS = {"ResolutionFromImage": ResolutionFromImage}
NODE_DISPLAY_NAME_MAPPINGS = {"ResolutionFromImage": "Resolution from Image"}
