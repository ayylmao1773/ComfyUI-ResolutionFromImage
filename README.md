# Resolution from Image

A ComfyUI custom node that calculates a target resolution from an input image for image editing and face swapping workflows. It returns integer `width` and `height` values you can wire into a resize or latent node.

## Install

Copy the `ComfyUI-ResolutionFromImage` folder into `ComfyUI/custom_nodes/` and restart ComfyUI. Search for **Resolution from Image** in the node menu. The node has no extra dependencies.

## Use

1. Connect the image you want to edit or use in the swap to the `image` input.
2. Click the **Megapixels** value and type your target pixel count in millions.
3. Click the **Multiple of** value and type the divisor your workflow needs, such as `32`.
4. Choose **Aspect ratio**: **From image** preserves the input ratio (the default), or select `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `9:16`, `16:9`, or `21:9`.
5. Connect `width` and `height` to the downstream node's dimension inputs.

The calculation uses the selected ratio and megapixel target, then rounds each dimension to the nearest positive multiple. The resulting pixel count and aspect ratio can shift slightly after rounding. With **From image**, a 1920 × 1080 input at 1 MP with a multiple of 32 produces 1344 × 736. Selecting **1:1 (Square)** at the same settings produces 992 × 992.

This node only calculates dimensions; resizing, cropping, or padding the image happens in the downstream node. Existing workflows that omit `aspect_ratio` keep using the image's ratio. After updating, restart ComfyUI and refresh the browser to load the new dropdown.

The workflow node ID is `ResolutionFromImage`.
