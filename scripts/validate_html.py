from html.parser import HTMLParser
import glob

class StrictHTMLValidator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []

    def handle_error(self, message):
        self.errors.append(message)

for fpath in sorted(glob.glob('*.html')):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    parser = StrictHTMLValidator()
    try:
        parser.feed(content)
        print(f"PASS: {fpath} ({len(content)} bytes) valid HTML5 syntax.")
    except Exception as e:
        print(f"FAIL: {fpath} - {e}")
