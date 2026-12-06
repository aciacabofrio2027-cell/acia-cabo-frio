import glob

whatsapp_btn = '''  <!-- Floating WhatsApp Action -->
  <a href="https://wa.me/552230584186?text=Ol%C3%A1!%20Gostaria%20de%20informa%C3%A7%C3%B5es%20sobre%20a%20ACIA%20Cabo%20Frio." target="_blank" rel="noopener noreferrer" class="fixed bottom-6 right-6 z-50 flex items-center gap-2 px-4 py-2.5 bg-secondary text-white rounded-full shadow-lg hover:bg-emerald-800 transition-all hover:scale-105" title="Falar no WhatsApp da ACIA">
    <span class="material-symbols-outlined text-[22px]">chat</span>
    <span class="text-xs font-bold hidden sm:inline">WhatsApp ACIA</span>
  </a>
'''

for hf in glob.glob('*.html'):
    with open(hf, 'r', encoding='utf-8') as f:
        content = f.read()
    if 'wa.me/552230584186' not in content or 'fixed bottom-6 right-6' not in content:
        content = content.replace('</body>', whatsapp_btn + '\n</body>')
        with open(hf, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Added floating WhatsApp button to {hf}")
    else:
        print(f"WhatsApp button already present in {hf}")
