# -*- coding: utf-8 -*-
import re

def update_guia_turismo():
    with open('guia-turismo.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Wi-Fi Dedicado -> Internet Rápida sem Fio
    content = content.replace('Wi-Fi Dedicado', 'Internet Rápida sem Fio')

    # 2. Pet Friendly -> Aceita Animais de Estimação
    content = content.replace('Pet Friendly', 'Aceita Animais de Estimação')

    # 3. Hotel Malibu Palace Resort -> Hotel Malibu Palace
    content = content.replace('Hotel Malibu Palace Resort', 'Hotel Malibu Palace')

    # 4. Corporativo Prime -> Hospedagem Corporativa Especial
    content = content.replace('Corporativo Prime', 'Hospedagem Corporativa Especial')

    # 5. Spa & Yoga -> Espaço de Relaxamento & Yoga
    content = content.replace('Spa & Yoga', 'Espaço de Relaxamento & Yoga')

    # 6. Restaurante do Canal Prime -> Restaurante do Canal - Alta Gastronomia
    content = content.replace('Restaurante do Canal Prime', 'Restaurante do Canal - Alta Gastronomia')

    # 7. wifi icon -> SVG
    wifi_svg = '<svg class="w-5 h-5 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.111 16.404a5.5 5.5 0 017.778 0M12 20h.01m-7.08-7.071c3.904-3.905 10.236-3.905 14.14 0M1.394 9.393c5.857-5.857 15.355-5.857 21.213 0"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[20px]">wifi</span>', wifi_svg)

    # 8. store icon -> SVG
    store_svg = '<svg class="w-6 h-6 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[24px]">store</span>', store_svg)

    # 9. business icon -> SVG
    building_svg = '<svg class="w-5 h-5 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[20px]">business</span>', building_svg)

    # 10. check icon ligatures in airport card -> SVG check
    check_svg = '<svg class="w-4 h-4 text-teal-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-secondary-fixed text-[18px]">check</span>', check_svg)

    # 11. hub -> ponto central de conexão
    content = content.replace('Cabo Frio é o hub natural da Região dos Lagos', 'Cabo Frio é o ponto central de conexão da Região dos Lagos')

    # 12. design autoral -> criação e modelagem própria
    content = content.replace('design autoral', 'criação e modelagem própria')

    # 13. CÓDIGO IATA: CFB -> Identificação do Aeroporto: CFB
    content = content.replace('CÓDIGO IATA: CFB', 'Identificação do Aeroporto: CFB')

    with open('guia-turismo.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("guia-turismo.html updated.")


def update_observatorio():
    with open('observatorio-economico.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Hub Internacional Regional -> Centro de Conexões da Região
    content = content.replace('Hub Internacional Regional', 'Centro de Conexões da Região')

    # 2. Baixar Relatório Mensal de Conjuntura (PDF) -> Baixar Relatório Mensal de Economia (Documento Digital)
    content = content.replace('Baixar Relatório Mensal de Conjuntura (PDF)', 'Baixar Relatório Mensal de Economia (Documento Digital)')

    # 3. close icon -> SVG
    close_svg = '<svg class="w-4 h-4 text-slate-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-[18px]">close</span>', close_svg)

    # 4. business icon in footer -> SVG
    building_svg = '<svg class="w-5 h-5 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[20px]">business</span>', building_svg)

    with open('observatorio-economico.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("observatorio-economico.html updated.")


def update_ofertas_prime():
    with open('ofertas-prime.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. design autoral -> criação e modelagem própria
    content = content.replace('design autoral', 'criação e modelagem própria')

    # 2. Busca Ativa • Cabo Frio Prime -> Busca Inteligente • Empresas Recomendadas
    content = content.replace('Busca Ativa • Cabo Frio Prime', 'Busca Inteligente • Empresas Recomendadas')

    # 3. Pré-Credenciamento Prime -> Cadastro de Empresas no Ofertas Prime
    content = content.replace('Pré-Credenciamento Prime', 'Cadastro de Empresas no Ofertas Prime')

    # 4. business icon in footer -> SVG
    building_svg = '<svg class="w-5 h-5 text-secondary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>'
    content = content.replace('<span class="material-symbols-outlined text-secondary text-[20px]">business</span>', building_svg)

    with open('ofertas-prime.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("ofertas-prime.html updated.")


def update_index():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. consultorias em marketing -> consultorias em divulgação e vendas
    content = content.replace('consultorias em marketing e oficinas financeiras', 'consultorias em divulgação comercial e oficinas financeiras')

    # 2. Coworking in select option
    content = content.replace('Uso de Salas de Reunião e Coworking', 'Uso de Salas de Reunião e Espaço de Trabalho Compartilhado')

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("index.html updated.")

if __name__ == '__main__':
    update_guia_turismo()
    update_observatorio()
    update_ofertas_prime()
    update_index()
