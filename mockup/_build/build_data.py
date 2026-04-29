"""Build assets/js/data.js from the source spreadsheets.

Lives at:        mockup/_build/build_data.py
Reads sources:   workspace root (../../*.xlsx)
Writes data.js:  mockup/assets/js/data.js
Writes review:   mockup/_build/publications-tagged.csv
Run with:        python3 mockup/_build/build_data.py
"""
import os, json, re, csv
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_ROOT = os.path.dirname(SCRIPT_DIR)          # mockup/
WORKSPACE = os.path.dirname(SITE_ROOT)            # Personal Website/
ROOT = SCRIPT_DIR                                  # backwards-compat for the review-csv path below


# Topic auto-tagger (keyword based)
def tag_topics(text):
    if not isinstance(text, str):
        return []
    t = text.lower()
    tags = []
    if any(k in t for k in [
        'china', 'beijing', 'huawei', 'smic', 'byd', 'taiwan', 'deepseek',
        'microchip tech war', 'chinese', 'chip race', 'tech war'
    ]):
        tags.append('us-china')
    if any(k in t for k in [
        'export control', 'export-control', 'chip ban', 'semiconductor export',
        'nvidia', 'asml', 'lithograph', 'dutch', 'japanese', 'allied export',
        'updated.*export', 'biden.*export', 'outbound investment', 'choking off'
    ]):
        tags.append('export-controls')
    if any(k in t for k in [
        'pentagon', 'dod', 'military', 'defense', 'autonomous weapon',
        'lethal', 'jaic', 'autonomy', 'weapons', 'fighter aircraft',
        'collaborative combat', 'maven', 'industrial base', 'national security',
        'project maven'
    ]):
        tags.append('defense-ai')
    if any(k in t for k in [
        'summit', 'g7', 'g-7', 'g 7', 'diplomacy', 'treaty', 'un ai',
        'bletchley', 'seoul', 'hiroshima', 'italian g7', 'africa',
        'cooperative ai governance'
    ]):
        tags.append('ai-diplomacy')
    if any(k in t for k in [
        'safety', 'agi', 'existential', 'alignment', 'frontier model',
        'x-risk', 'biosecurity', 'bioterrorism', 'safety institute',
        'regulation', 'executive order', 'eo on ai', 'ai act', 'policy',
        'governance', 'hearing', 'testimony', 'congress', 'senate',
        'white house', 'biden', 'forecast', 'forum', 'national security memorandum',
        'augustine'
    ]):
        tags.append('policy-safety-governance')
    return tags


def build_press():
    df = pd.read_excel(os.path.join(WORKSPACE, 'Greg Allen News Clips v3.xlsx'),
                       sheet_name='Media Hits')
    df = df[['Publication Date', 'Outlet', 'Article Title', 'URL', 'Tier 1']].copy()
    df['Outlet'] = df['Outlet'].str.strip().replace({'POLITICO': 'Politico'})
    df['Publication Date'] = pd.to_datetime(df['Publication Date']).dt.strftime('%Y-%m-%d')
    df.columns = ['date', 'outlet', 'title', 'url', 'tier1']
    df['tier1'] = df['tier1'] == 'Yes'
    df['topics'] = df['title'].apply(tag_topics)
    return df.to_dict(orient='records')


def build_speaking():
    se = pd.read_excel(os.path.join(WORKSPACE, 'Greg Allen News Clips v3.xlsx'),
                       sheet_name='Speaking Events', header=1)
    se = se[se['Date'].notna()][['Date', 'Speaking Event', 'Organizer', 'Title', 'Type']].copy()
    se['Date'] = pd.to_datetime(se['Date']).dt.strftime('%Y-%m-%d')
    se.columns = ['date', 'event', 'organizer', 'talk_title', 'type']
    se = se.fillna('')
    return se.to_dict(orient='records')


# Type normalization: spreadsheet types -> our internal types
TYPE_MAP = {
    'Report':              'report',
    'Op-Ed':               'op-ed',
    'Commentary':          'commentary',
    'Critical Questions':  'critical-questions',
    'Testimony':           'testimony',
    'Translations':        'translation',
}

# Signature pieces — the curated "Selected work" set, with cover image filenames.
# Cover images live at mockup/assets/images/covers/{filename}
# If a file doesn't exist, the rendering falls back to a styled placeholder.
SIGNATURE_PIECES = {
    'https://www.csis.org/analysis/understanding-us-allies-current-legal-authority-implement-ai-and-semiconductor-export':
        'allies-legal-authority.jpg',
    'https://www.csis.org/analysis/deepseek-huawei-export-controls-and-future-us-china-ai-race':
        'deepseek-huawei.jpg',
    'https://www.csis.org/analysis/mapping-semiconductor-supply-chain-critical-role-indo-pacific-region':
        'mapping-supply-chain.jpg',
    'https://www.csis.org/analysis/six-questions-every-dod-ai-and-autonomy-program-manager-needs-be-prepared-answer':
        'six-questions-dod.jpg',
    'https://www.csis.org/analysis/why-us-defense-industrial-base-so-isolated-us-economy':
        'defense-industrial-base.jpg',
    'https://www.csis.org/analysis/department-defenses-collaborative-combat-aircraft-program-good-news-bad-news-and':
        'cca-program.jpg',
    'https://www.csis.org/analysis/ai-safety-institute-international-network-next-steps-and-recommendations':
        'ai-safety-network.jpg',
    'https://www.cnas.org/publications/reports/understanding-chinas-ai-strategy':
        'understanding-chinas-ai.jpg',
    'https://www.belfercenter.org/publication/artificial-intelligence-and-national-security':
        'ai-and-national-security.jpg',
}


def is_signature(item):
    return item.get('url') in SIGNATURE_PIECES


def cover_image_for(item):
    return SIGNATURE_PIECES.get(item.get('url'))


# Pieces that ARE direct PDF URLs (or where we've confirmed a hosted PDF)
PDF_URLS = {
    'https://apps.dtic.mil/sti/pdfs/AD1099286.pdf':
        'https://apps.dtic.mil/sti/pdfs/AD1099286.pdf',
}


def slugify(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9\s-]', '', s)
    s = re.sub(r'\s+', '-', s).strip('-')
    return s[:80]


def build_publications():
    df = pd.read_excel(os.path.join(WORKSPACE, 'Publications.xlsx'),
                       sheet_name='Publications', header=1)
    df = df[df['Title'].notna()].copy()
    df['Date Published'] = pd.to_datetime(df['Date Published']).dt.strftime('%Y-%m-%d')

    items = []
    for _, r in df.iterrows():
        title = str(r['Title']).strip()
        item = {
            'date':      r['Date Published'],
            'title':     title,
            'publisher': str(r['Publisher']).strip(),
            'type':      TYPE_MAP.get(str(r['Type']).strip(), 'commentary'),
            'url':       str(r['Url']).strip() if pd.notna(r['Url']) else '',
            'topics':    tag_topics(title),
            'slug':      slugify(title),
            'summary':   '',  # populated only for sample item template
        }
        item['signature'] = is_signature(item)
        cover = cover_image_for(item)
        if cover:
            item['cover_image'] = 'assets/images/covers/' + cover
        if item['url'] in PDF_URLS:
            item['pdf_url'] = PDF_URLS[item['url']]
        items.append(item)

    # Sort reverse-chronological
    items.sort(key=lambda x: x['date'], reverse=True)
    return items


def build_topics():
    return [
        {"slug": "us-china",         "name": "US–China AI competition",
         "desc": "Strategic competition over artificial intelligence between the United States and China.",
         "accent": "#B85541"},
        {"slug": "export-controls",  "name": "Export controls",
         "desc": "US and allied controls on advanced semiconductors, manufacturing equipment, and AI model weights.",
         "accent": "#C68A2E"},
        {"slug": "defense-ai",       "name": "Defense AI",
         "desc": "AI inside the Department of Defense — autonomy, software-defined warfare, contracting.",
         "accent": "#6B5848"},
        {"slug": "ai-diplomacy",     "name": "AI diplomacy",
         "desc": "Bilateral and multilateral diplomacy around AI — G7, AI Safety Summits, and the role of allies.",
         "accent": "#B85541"},
        {"slug": "policy-safety-governance", "name": "AI Policy, Safety, and Governance",
         "desc": "U.S. and international policy, frontier AI safety, and the governance architecture connecting them — executive and legislative action, agency rule-making, the international AI Safety Reports, and the question of who governs AI.",
         "accent": "#788E5A"},
    ]


TOP_OUTLETS = [
    'The New York Times', 'Bloomberg', 'Financial Times', 'NPR',
    'The Economist', 'The Washington Post', 'Wall Street Journal',
    'Politico', 'Reuters', 'CNN', 'Fox News', 'BBC', 'CNBC',
    'Fox Business', 'TIME', 'WIRED', 'Foreign Affairs',
]


def write_review_csv(publications):
    """Emit a CSV for Greg to review the auto-tagged topics."""
    out = os.path.join(ROOT, 'publications-tagged.csv')
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Date', 'Title', 'Publisher', 'Type', 'Auto-tagged topics',
                    'Override topics (edit me)', 'Signature?', 'URL'])
        for p in publications:
            w.writerow([
                p['date'],
                p['title'],
                p['publisher'],
                p['type'],
                '; '.join(p['topics']),
                '',
                'YES' if p['signature'] else '',
                p['url'],
            ])
    return out


def main():
    publications = build_publications()
    press_clips  = build_press()
    speaking_events = build_speaking()
    topics       = build_topics()
    bigger_outlets = sorted(set(
        [c['outlet'] for c in press_clips if c['tier1']]
    ))

    data_js = (
        "// Auto-generated site data — do not edit by hand.\n"
        "// Source spreadsheets in workspace root.\n"
        "// Regenerate with: python3 mockup/build_data.py\n\n"
        "window.SITE_DATA = "
        + json.dumps({
            'pressClips':       press_clips,
            'speakingEvents':   speaking_events,
            'publications':     publications,
            'writingItems':     publications,  # alias for legacy code paths
            'topics':           topics,
            'topOutlets':       TOP_OUTLETS,
            'biggerOutlets':    bigger_outlets,
        }, ensure_ascii=False)
        + ";\n"
    )

    with open(os.path.join(SITE_ROOT, 'assets/js/data.js'), 'w', encoding='utf-8') as f:
        f.write(data_js)

    review_path = write_review_csv(publications)

    sig = [p for p in publications if p['signature']]
    print(f"publications:       {len(publications)}")
    print(f"  signature:        {len(sig)}")
    print(f"  with hosted PDF:  {sum(1 for p in publications if p.get('pdf_url'))}")
    print(f"press clips:        {len(press_clips)}")
    print(f"  tier 1:           {sum(1 for c in press_clips if c['tier1'])}")
    print(f"speaking events:    {len(speaking_events)}")
    print(f"data.js:            {os.path.join(SITE_ROOT, 'assets/js/data.js')}")
    print(f"  size:             {len(data_js):,} bytes")
    print(f"review csv:         {review_path}")
    print()
    print("Type counts:")
    types = {}
    for p in publications:
        types[p['type']] = types.get(p['type'], 0) + 1
    for k in sorted(types, key=lambda x: -types[x]):
        print(f"  {k:20s}  {types[k]}")
    print()
    print("Topic auto-tag counts:")
    topic_counts = {}
    for p in publications:
        for t in p['topics']:
            topic_counts[t] = topic_counts.get(t, 0) + 1
    for k in sorted(topic_counts, key=lambda x: -topic_counts[x]):
        print(f"  {k:20s}  {topic_counts[k]}")
    untagged = [p for p in publications if not p['topics']]
    print(f"  (untagged)            {len(untagged)}")
    if untagged:
        print("Untagged titles (worth a manual review):")
        for p in untagged:
            print(f"    {p['date']}  {p['title'][:80]}")


if __name__ == '__main__':
    main()
