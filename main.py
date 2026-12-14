"""Fill Every Slot — reusable product-photo prompt formula plus filled example."""

import os

ENTRY = (
    "FORMULA: Commercial product photo of [PRODUCT] set upon a [SURFACE]. "
    "Camera angle: [ANGLE] perspective. "
    "Lens: [LENS] macro lens, f/[APERTURE] aperture. "
    "Lighting: [PRIMARY LIGHTING] with [SECONDARY LIGHTING] highlights. "
    "Background: clean [BACKGROUND MATERIAL/COLOR] wall. "
    "Style: high-end catalog photography, ultra-detailed texture, balanced exposure. "
    "EXAMPLE: Commercial product photo of a matte black wireless earbud case set upon a brushed aluminum pedestal. "
    "Camera angle: 45-degree elevated perspective. "
    "Lens: 100mm macro lens, f/5.6 aperture. "
    "Lighting: dual softbox diffuse lighting with cool rim highlights. "
    "Background: clean slate grey concrete wall. "
    "Style: high-end catalog photography, ultra-detailed texture, balanced exposure."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
