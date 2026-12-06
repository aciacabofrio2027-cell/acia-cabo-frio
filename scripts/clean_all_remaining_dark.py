# -*- coding: utf-8 -*-
import re

def clean_guia_turismo():
    with open('guia-turismo.html', 'r', encoding='utf-8') as f:
        content = f.read()

    content = content.replace(
        'class="stay-filter-btn px-space-sm py-1 rounded-full text-label-sm font-label-sm bg-primary text-on-primary"',
        'class="stay-filter-btn px-space-sm py-1 rounded-full text-label-sm font-label-sm bg-secondary text-white font-semibold shadow-sm"'
    )
    content = content.replace(
        'class="food-filter-btn px-space-sm py-1 rounded-full text-label-sm font-label-sm bg-primary text-on-primary"',
        'class="food-filter-btn px-space-sm py-1 rounded-full text-label-sm font-label-sm bg-secondary text-white font-semibold shadow-sm"'
    )
    content = content.replace(
        'class="absolute bottom-3 left-3 bg-primary text-on-primary text-label-sm font-label-sm px-2 py-1 rounded"',
        'class="absolute bottom-3 left-3 bg-white/95 text-teal-900 border border-slate-200/80 font-semibold text-label-sm px-2.5 py-1 rounded-md shadow-sm"'
    )
    content = content.replace('w-3 h-3 rounded-full bg-primary', 'w-3 h-3 rounded-full bg-secondary')
    
    content = content.replace(
        "btnPt.className = 'px-space-sm py-1 rounded font-label-md text-label-md transition-all bg-primary text-on-primary shadow-sm flex items-center gap-1';",
        "btnPt.className = 'px-space-sm py-1 rounded font-label-md text-label-md transition-all bg-secondary text-white font-semibold shadow-sm flex items-center gap-1';"
    )
    content = content.replace(
        "btnEs.className = 'px-space-sm py-1 rounded font-label-md text-label-md transition-all bg-primary text-on-primary shadow-sm flex items-center gap-1';",
        "btnEs.className = 'px-space-sm py-1 rounded font-label-md text-label-md transition-all bg-secondary text-white font-semibold shadow-sm flex items-center gap-1';"
    )

    with open('guia-turismo.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("guia-turismo.html fully cleaned.")


def clean_observatorio():
    with open('observatorio-economico.html', 'r', encoding='utf-8') as f:
        content = f.read()

    content = content.replace('bg-primary-container', 'bg-secondary')

    content = content.replace(
        'class="quarter-tab-btn px-space-md py-space-xs rounded-md bg-primary text-on-primary font-label-md text-label-md transition-all shadow-sm"',
        'class="quarter-tab-btn px-space-md py-space-xs rounded-md bg-secondary text-white font-semibold font-label-md text-label-md transition-all shadow-sm"'
    )

    content = content.replace(
        'px-space-sm py-1 bg-primary text-on-primary rounded-md font-label-sm text-label-sm font-bold',
        'px-space-sm py-1 bg-white/95 text-teal-900 border border-slate-200/80 rounded-md font-label-sm text-label-sm font-bold shadow-sm'
    )

    content = content.replace(
        'class="w-full sm:w-auto inline-flex items-center justify-center gap-space-xs px-space-lg py-space-sm bg-primary text-on-primary rounded-lg font-label-md text-label-md hover:bg-inverse-surface transition-all shadow-md"',
        'class="w-full sm:w-auto inline-flex items-center justify-center gap-space-xs px-space-lg py-space-sm rounded-xl glass-btn-primary font-semibold text-sm shadow-md transition-all"'
    )

    with open('observatorio-economico.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("observatorio-economico.html fully cleaned.")

if __name__ == '__main__':
    clean_guia_turismo()
    clean_observatorio()
