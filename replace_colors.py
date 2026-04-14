import sys

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    replacements = {
        # Primary Hex
        "#aaffdc": "#049e84",
        "#00fdc1": "#049e84",
        "#00edb4": "#049e84",
        "#006c51": "#049e84",
        "#00654b": "#ffffff", # on-primary
        
        # Secondary Hex
        "#d0f050": "#049e84",
        "#c3e143": "#049e84",
        "#546500": "#049e84",
        "#495800": "#ffffff", # on-secondary
        
        # Primary RGB
        "rgba(0, 253, 193": "rgba(4, 158, 132",
        "rgba(170, 255, 220": "rgba(4, 158, 132",
        "rgba(0,253,193": "rgba(4,158,132",
        "rgba(170,255,220": "rgba(4,158,132",
        
        # Secondary RGB
        "rgba(208, 240, 80": "rgba(4, 158, 132",
        "rgba(208,240,80": "rgba(4,158,132"
    }

    for target, replacement in replacements.items():
        content = content.replace(target, replacement)
        # Handle uppercase hex just in case
        if target.startswith("#"):
            content = content.replace(target.upper(), replacement)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    process_file('index.html')
