from math import floor, sqrt


ASPECT_RATIOS = {
    "From image": None,
    "1:1 (Square)": (1, 1),
    "2:3 (Portrait Photo)": (2, 3),
    "3:2 (Photo)": (3, 2),
    "3:4 (Portrait Standard)": (3, 4),
    "4:3 (Standard)": (4, 3),
    "9:16 (Portrait Widescreen)": (9, 16),
    "16:9 (Widescreen)": (16, 9),
    "21:9 (Ultrawide)": (21, 9),
}


class ResolutionFromImage:
    CATEGORY = "image"
    DESCRIPTION = "Calculate a target width and height from an image's aspect ratio or a selected preset."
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
                        "tooltip": "Round each dimension to a positive multiple of this value.",
                    },
                ),
            },
            "optional": {
                "aspect_ratio": (
                    list(ASPECT_RATIOS),
                    {
                        "display_name": "Aspect ratio",
                        "default": "From image",
                        "tooltip": "Use the image's aspect ratio or choose a target ratio. Only output dimensions change; the image is not resized or cropped.",
                    },
                ),
            },
        }

    def calculate(self, image, megapixels, multiple_of, aspect_ratio="From image"):
        if aspect_ratio == "From image":
            _, source_height, source_width, _ = image.shape
        else:
            source_width, source_height = ASPECT_RATIOS[aspect_ratio]
        scale = sqrt(megapixels * 1_000_000 / (source_width * source_height))

        width_steps = max(1, floor(source_width * scale / multiple_of + 0.5))
        height_steps = max(1, floor(source_height * scale / multiple_of + 0.5))
        return width_steps * multiple_of, height_steps * multiple_of


NODE_CLASS_MAPPINGS = {"ResolutionFromImage": ResolutionFromImage}
NODE_DISPLAY_NAME_MAPPINGS = {"ResolutionFromImage": "Resolution from Image"}
