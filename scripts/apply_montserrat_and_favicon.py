import glob
import re

files = sorted(glob.glob("*.html"))

for fname in files:
    with open(fname, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Update Favicon to icone.png
    # Replace existing favicon link
    fav_replacement = (
        '<!-- Favicon -->\n'
        '  <link rel="icon" type="image/png" href="assets/img/icone.png"/>\n'
        '  <link rel="shortcut icon" type="image/png" href="assets/img/icone.png"/>\n'
        '  <link rel="apple-touch-icon" href="assets/img/icone.png"/>'
    )
    content = re.sub(
        r'(?:<!--\s*Favicon\s*-->\s*)?<link[^>]*rel=["\']icon["\'][^>]*href=["\'][^"\']*logo-acia\.png["\'][^>]*>',
        fav_replacement,
        content,
        flags=re.IGNORECASE
    )

    # 2. Update Google Fonts Link
    # Replace Hanken Grotesk & Syne with Montserrat
    content = re.sub(
        r'<link[^>]*family=Hanken\+Grotesk[^>]*>',
        '<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,100..900;1,100..900&amp;display=swap" rel="stylesheet"/>',
        content,
        flags=re.IGNORECASE
    )

    # Ensure preconnect to gstatic exists if preconnect to googleapis exists
    if 'rel="preconnect" href="https://fonts.googleapis.com"' in content and 'fonts.gstatic.com' not in content:
        content = content.replace(
            '<link rel="preconnect" href="https://fonts.googleapis.com">',
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        )

    # 3. Update Tailwind fontFamily configs
    # For Syne and Hanken Grotesk in Tailwind configs
    content = re.sub(
        r'\[\s*["\']Syne["\'](?:\s*,\s*["\']sans-serif["\'])?\s*\]',
        '["Montserrat", "sans-serif"]',
        content
    )
    content = re.sub(
        r'\[\s*["\']Hanken Grotesk["\'](?:\s*,\s*["\']sans-serif["\'])?\s*\]',
        '["Montserrat", "sans-serif"]',
        content
    )

    # 4. In style blocks, add font-family: 'Montserrat', sans-serif to body/html
    if "font-family: 'Montserrat'" not in content and 'font-family:"Montserrat"' not in content:
        content = content.replace(
            '@layer base {',
            '@layer base {\n      html, body {\n        font-family: "Montserrat", sans-serif;\n      }'
        )
        content = content.replace(
            '@layer base{html,body{',
            '@layer base{html,body{font-family:"Montserrat",sans-serif;'
        )

    with open(fname, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {fname}")

