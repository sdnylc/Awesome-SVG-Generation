"""Recompute the published 15-work selection from the two frozen ledgers.

Run: python3 select-representatives.py
No network, credentials, manuscript source, or third-party packages are required.
The command checks the frozen selected keys and prints the full candidate ranking.
"""
import json
from pathlib import Path

def select(corpus, citations):
    rows = corpus['records']
    metrics = {r['key']: r for r in citations['records']}
    lenses = [
        'Raster fitting / differentiable vector rendering',
        'Layered geometric vectorization',
        'Semantic object/part decomposition and construction',
        'Text-driven stroke/sketch optimization',
        'Text-driven filled-path optimization',
        'Reference-style vector generation',
        'Font and glyph generation',
        'VAE / latent reconstruction of general graphics',
        'Vector-native diffusion generation',
        'Autoregressive path-command generation',
        'Compressed or component-token generation',
        'Native SVG-code generation and document reconstruction',
        'Reasoning / reinforcement-learning post-training',
        'Instruction-based editing of existing SVG content',
        'Vector animation',
    ]
    selected, groups = [], []
    for num, name in enumerate(lenses, 1):
        pool = [r for r in rows if r['main_table_eligible'] and r['display_lens'] == num]
        assert pool, name
        missing = [r['key'] for r in pool if metrics[r['key']]['citations'] is None or not metrics[r['key']]['record_date']]
        def order(r):
            m = metrics[r['key']]
            date = m['record_date'] or str(r['publication']['year']) + '-01-01'
            if missing: return (-r['publication']['rank'], date, r['key'])
            return (-r['publication']['rank'], -m['citations_per_year'], -m['citations'], date, r['key'])
        ranked = sorted(pool, key=order)
        chosen = ranked[0]['key']
        selected.append(chosen)
        candidates = []
        for i, r in enumerate(ranked, 1):
            m = metrics[r['key']]
            candidates.append(dict(key=r['key'],name=r['name'],rank=i,publication_rank=r['publication']['rank'],publication_venue=r['publication']['venue'],publication_source=r['publication']['evidence_url'],citations=m['citations'],record_date=m['record_date'],citations_per_year=m['citations_per_year'],assignment_rationale=r['coding_rationale'],selected=i==1))
        groups.append(dict(lens=num,name=name,selected_key=chosen,ranking_mode='publication_then_date_fallback' if missing else 'publication_then_citation_rate',missing_citation_keys=missing,candidates=candidates))
    return dict(protocol='audit-protocol.md', snapshot_date='2026-10-10', selection_unit='One work per predeclared primary display lens', selected_keys=selected, groups=groups)

if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    result = select(json.loads((root/'corpus-audit.json').read_text()), json.loads((root/'citation-snapshot.json').read_text()))
    expected = json.loads((root/'representative-selection.json').read_text())
    assert result == expected, 'Frozen rankings differ from the current rule/inputs'
    print(json.dumps(result, ensure_ascii=False, indent=2))
