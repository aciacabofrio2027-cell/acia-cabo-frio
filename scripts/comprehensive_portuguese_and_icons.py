# -*- coding: utf-8 -*-
import glob, re

SVG_STORE = '<svg class="w-7 h-7 text-teal-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/></svg>'
SVG_CHAT = '<svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"/></svg>'
SVG_BUILDING = '<svg class="w-5 h-5 text-secondary flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>'
SVG_CALL = '<svg class="w-4 h-4 text-secondary flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"/></svg>'
SVG_MAIL = '<svg class="w-4 h-4 text-secondary flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"/></svg>'
SVG_SEND = '<svg class="w-4 h-4 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"/></svg>'

for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    orig = content

    # 1. Replace storefront icon ligature
    content = content.replace('<span class="material-symbols-outlined text-3xl">storefront</span>', SVG_STORE)
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[24px]">store</span>', SVG_STORE)

    # 2. Replace chat in floating WhatsApp button
    content = content.replace('<span class="material-symbols-outlined text-[24px]">chat</span>', SVG_CHAT)
    content = content.replace('<span class="material-symbols-outlined text-xl">chat</span>', SVG_CHAT)

    # 3. Replace business icon in footer
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[20px] mt-0.5">business</span>', SVG_BUILDING)
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[20px]">business</span>', SVG_BUILDING)

    # 4. Replace call and mail in addresses
    content = content.replace('<span class="material-symbols-outlined text-secondary text-lg">call</span>', SVG_CALL)
    content = content.replace('<span class="material-symbols-outlined text-secondary text-lg">mail</span>', SVG_MAIL)
    content = content.replace('<span class="material-symbols-outlined text-secondary text-base">call</span>', SVG_CALL)
    content = content.replace('<span class="material-symbols-outlined text-secondary text-base">mail</span>', SVG_MAIL)

    # 5. English words in visible content
    content = content.replace('Spa &amp; Yoga', 'Espaço de Relaxamento &amp; Bem-Estar')
    content = content.replace('Spa & Yoga', 'Espaço de Relaxamento & Bem-Estar')
    content = content.replace('design exportado para mais de 20 países', 'modelagens e coleções de moda exportadas para mais de 20 países')
    content = content.replace('design exportado para mais de 20 pases', 'modelagens e coleções de moda exportadas para mais de 20 países')
    content = content.replace('design autoral', 'criação e modelagem própria')
    content = content.replace('Wi-Fi Dedicado', 'Internet Rápida sem Fio')
    content = content.replace('Pet Friendly', 'Aceita Animais de Estimação')
    content = content.replace('Hotel Malibu Palace Resort', 'Hotel Malibu Palace')
    content = content.replace('Corporativo Prime', 'Hospedagem Corporativa Especial')
    content = content.replace('Restaurante do Canal Prime', 'Restaurante do Canal - Alta Gastronomia')
    content = content.replace('Cabo Frio é o hub natural da Região dos Lagos', 'Cabo Frio é o ponto central de conexão da Região dos Lagos')
    content = content.replace('Cabo Frio  o hub natural da Regio dos Lagos', 'Cabo Frio é o ponto central de conexão da Região dos Lagos')
    content = content.replace('Hub Internacional Regional', 'Centro de Conexões da Região')
    content = content.replace('Busca Ativa • Cabo Frio Prime', 'Busca Inteligente • Empresas Recomendadas')
    content = content.replace('Busca Ativa  Cabo Frio Prime', 'Busca Inteligente • Empresas Recomendadas')
    content = content.replace('Pré-Credenciamento Prime', 'Cadastro de Empresas no Ofertas Prime')
    content = content.replace('Pr-Credenciamento Prime', 'Cadastro de Empresas no Ofertas Prime')
    content = content.replace('consultorias em marketing e oficinas financeiras', 'consultorias em divulgação comercial e oficinas financeiras')
    content = content.replace('Baixar Relatório Mensal de Conjuntura (PDF)', 'Baixar Relatório Mensal de Economia (Documento Digital)')
    content = content.replace('Baixar Relatrio Mensal de Conjuntura (PDF)', 'Baixar Relatório Mensal de Economia (Documento Digital)')
    content = content.replace('CÓDIGO IATA: CFB', 'Identificação do Aeroporto: CFB')
    content = content.replace('CDIGO IATA: CFB', 'Identificação do Aeroporto: CFB')

    if content != orig:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Updated {f}")
    else:
        print(f"No changes needed for {f}")
