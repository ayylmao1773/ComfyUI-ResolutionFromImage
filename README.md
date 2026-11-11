# Resolution from Image

A ComfyUI custom node that calculates a target resolution from an input image for image editing and face swapping workflows. It returns integer `width` and `height` values you can wire into a resize or latent node.

## Install

Copy the `ComfyUI-ResolutionFromImage` folder into `ComfyUI/custom_nodes/` and restart ComfyUI. Search for **Resolution from Image** in the node menu. The node has no extra dependencies.

## Use

1. Connect the image you want to edit or use in the swap to the `image` input.
2. Click the **Megapixels** value and type your target pixel count in millions.
3. Click the **Multiple of** value and type the divisor your workflow needs, such as `32`.
4. Connect `width` and `height` to the downstream node's dimension inputs.

The calculation scales both dimensions by the same factor, then rounds each to the nearest positive multiple. The resulting pixel count and aspect ratio can shift slightly after rounding. A 1920 × 1080 input at 1 MP with a multiple of 32 produces 1344 × 736.

The workflow node ID is `ResolutionFromImage`.
