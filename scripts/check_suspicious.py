# -*- coding: utf-8 -*-
import re

with open('scripts/all_visible_words.txt', 'r', encoding='utf-8') as f:
    words = [line.strip() for line in f if line.strip()]

# Filter out obvious Portuguese suffixes or words
pt_suffixes = ('ado', 'ada', 'ados', 'adas', 'ido', 'ida', 'idos', 'idas',
               'mento', 'mentos', 'ante', 'entes', 'ente', 'antes',
               'cional', 'cionais', 'sual', 'oso', 'osa', 'osos', 'osas',
               'eiro', 'eira', 'eiros', 'eiras', 'ario', 'aria', 'arios',
               'vel', 'veis', 'ismo', 'ismos', 'ista', 'istas',
               'ando', 'endo', 'indo', 'aria', 'arias', 'aram', 'eram')

# Suspicious words that might be English
suspicious = []
for w in words:
    wl = w.lower()
    # Check if word contains k, w, y or characters/sequences common in English
    if any(c in wl for c in 'kwy') or wl in [
        'app', 'all', 'beach', 'best', 'board', 'booking', 'box', 'break',
        'briefing', 'buffet', 'business', 'call', 'card', 'case', 'cases',
        'center', 'chat', 'check', 'chef', 'city', 'club', 'coffee', 'con',
        'container', 'content', 'corner', 'custom', 'daily', 'dark', 'dashboard',
        'date', 'deck', 'delivery', 'design', 'desk', 'detail', 'direct',
        'discount', 'dock', 'download', 'drawer', 'drink', 'drinks', 'event',
        'events', 'expert', 'fast', 'feed', 'feedback', 'fit', 'fitness', 'flat',
        'flats', 'flyer', 'food', 'free', 'full', 'grid', 'guide', 'hall',
        'happy', 'help', 'high', 'home', 'hostel', 'hotel', 'house', 'hub',
        'icon', 'inbox', 'info', 'insight', 'insights', 'item', 'join', 'keep',
        'key', 'kit', 'know', 'label', 'last', 'lead', 'leads', 'light', 'link',
        'live', 'login', 'logo', 'lounge', 'low', 'lunch', 'mail', 'main',
        'master', 'masterclass', 'media', 'meet', 'meeting', 'menu', 'name',
        'nav', 'net', 'network', 'networking', 'news', 'newsletter', 'next',
        'night', 'off', 'office', 'offline', 'one', 'online', 'open', 'order',
        'out', 'outlet', 'package', 'page', 'panel', 'park', 'partner', 'party',
        'pass', 'pay', 'peak', 'performance', 'pet', 'pitch', 'place', 'plan',
        'play', 'plus', 'point', 'pool', 'pop', 'popup', 'post', 'premium',
        'press', 'price', 'prime', 'print', 'pro', 'profile', 'quick', 'rank',
        'ranking', 'rate', 'rating', 'ready', 'real', 'red', 'report', 'resort',
        'rest', 'review', 'ring', 'room', 'root', 'round', 'run', 'safe', 'sale',
        'sales', 'save', 'scan', 'search', 'seat', 'see', 'send', 'set', 'setup',
        'share', 'shop', 'shopping', 'show', 'showroom', 'site', 'size', 'slide',
        'smart', 'soft', 'space', 'speed', 'spot', 'staff', 'stage', 'stand',
        'stands', 'star', 'stars', 'start', 'state', 'station', 'status', 'stay',
        'step', 'stop', 'store', 'story', 'street', 'style', 'sun', 'sunset',
        'tag', 'team', 'tech', 'test', 'text', 'ticket', 'time', 'timing', 'tip',
        'top', 'total', 'touch', 'tour', 'track', 'trend', 'trending', 'trip',
        'user', 'view', 'vip', 'visit', 'voice', 'wait', 'wall', 'warm', 'watch',
        'water', 'wave', 'web', 'week', 'weekend', 'wellness', 'white', 'wifi',
        'win', 'work', 'workshop', 'workshops', 'world', 'year', 'yes', 'yoga', 'zone'
    ]:
        suspicious.append(w)

print(f"Suspicious words ({len(suspicious)}):")
for s in suspicious:
    print(s)
