import os

ENTRY = (
    "Kitchen Table Santal 33 Recipe (100g Batch): "
    "Sandalwood EO 32g, Cedarwood Virginian 15g, Papyrus Accord 10g, "
    "Cardamom Spice 8g, Orris/Iris Root 5g, Violet Leaf Absolute 5g, "
    "Ambrox Super 12g, Leather Accord 13g. "
    "Blend essential oils and accords thoroughly in a sanitized amber glass beaker, "
    "top up with 80% perfumer's alcohol base, seal airtight, and macerate in a dark cool drawer for 6 weeks. "
    "Safety: Always perform an inner elbow patch test 24 hours prior to full skin application."
)

def get_output_path():
    return os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.txt')

def main():
    path = get_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(ENTRY)
    print(f"Refactored entry successfully written to {path} ({len(ENTRY)} chars)")

if __name__ == '__main__':
    main()
