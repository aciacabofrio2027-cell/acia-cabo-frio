import re

content = open("guia-turismo.html", encoding="utf-8").read()
m = re.search(r'"fontFamily":\s*(\{[^}]+\})', content)
if m:
    print(m.group(0))
