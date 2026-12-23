from pathlib import Path
import importlib.util, json, re, subprocess
ROOT=Path('/workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo')
spec=importlib.util.spec_from_file_location('audit_layout', ROOT/'.ultramath/smxz9bl8j/m15/audit_layout.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
BASE=ROOT/'.scratch/synthesis-integration/final-candidate'
OUT=BASE/'visual'
results={}
for kind, count in [('simplified',93),('expanded',105)]:
    pdf=BASE/'pdf'/('single-paper.pdf' if kind=='simplified' else 'single-paper-expanded.pdf')
    md=BASE/('single-paper-1.md' if kind=='simplified' else 'single-paper-expanded-1.md')
    layout=mod.pages_from_layout(OUT/('candidate-'+kind)/'layout.txt')
    bbox=mod.bbox_pages(OUT/('candidate-'+kind)/'bbox.html')
    outline,dests,links=mod.parse_navigation(pdf,OUT,'candidate-'+kind)
    headings=[re.sub(r'^#{1,3}\s+','',x).strip() for x in md.read_text().splitlines() if re.match(r'^#{1,3}\s+',x)]
    missing=[(t,d) for t,d in outline if d not in dests]
    wrong=[(t,dests[d]) for t,d in outline if d in dests and mod.norm(t) not in mod.norm(layout[dests[d]-1])]
    bad=[x for x in links if not x['goto'] or x['target'] not in dests or not x['rect'] or x['rect'][0]<0 or x['rect'][1]<0 or x['rect'][2]>612 or x['rect'][3]>792]
    body_title_y=min(l['yMin'] for l in bbox[2]['lines'] if mod.norm(l['text'])==mod.norm(outline[0][0]))
    printed=[]
    for toc_page in (1,2,3):
        for line in bbox[toc_page-1]['lines']:
            if line['yMin']>720 or not line['words']: continue
            if toc_page==3 and line['yMin']>=body_title_y: continue
            last=line['words'][-1]['text']
            if re.fullmatch(r'\d+',last): printed.append((int(last),toc_page,float(line['yMin']),float(line['xMin']),line['text']))
    printed.sort(key=lambda x: (x[1], x[2], x[3]))
    target_pages=[dests[x[1]] for x in outline]
    footer_bad=[]
    for i,bp in enumerate(bbox,1):
        footer=[w for l in bp['lines'] for w in l['words'] if w['yMin']>730]
        if len(footer)!=1 or footer[0]['text']!=str(i): footer_bad.append([i,[w['text'] for w in footer]])
    fonts=(OUT/('candidate-'+kind)/'fonts.txt').read_text()
    font_lines=[x for x in fonts.splitlines()[2:] if x.strip()]
    fonts_ok=all(re.search(r'\byes\s+yes\s+yes\s+\d+\s+\d+\s*$',x) for x in font_lines)
    rows=['object\tsource_page\ttarget\ttarget_page\tx0\ty0\tx1\ty1']
    for x in links:
        rows.append(f"{x['object']}\t{x['source_page']}\t{x['target']}\t{dests.get(x['target'])}\t"+'\t'.join(map(str,x['rect'])))
    (OUT/f'{kind}-toc-links.tsv').write_text('\n'.join(rows)+'\n')
    canonical_targets=[]
    for x in links:
        if not canonical_targets or x['target']!=canonical_targets[-1]: canonical_targets.append(x['target'])
    result={
        'pages':len(layout),'headings':len(headings),'outline':len(outline),'links':len(links),
        'wrapped_duplicate_links':len(links)-len(canonical_targets),
        'outline_titles_match': [x[0] for x in outline]==headings,
        'missing_destinations':missing,'wrong_heading_pages':wrong,'bad_links':bad,
        'link_sequence_matches': canonical_targets==[x[1] for x in outline],
        'printed_toc_count':len(printed),'printed_toc_matches': [x[0] for x in printed]==target_pages,
        'toc_mismatches':[(i+1,printed[i],target_pages[i]) for i in range(min(len(printed),len(target_pages))) if printed[i][0]!=target_pages[i]],
        'footer_anomalies':footer_bad,'fonts':len(font_lines),'fonts_embedded_subset_unicode':fonts_ok,
    }
    result['pass']=(len(layout)==count and result['outline_titles_match'] and not missing and not wrong and not bad and result['link_sequence_matches'] and len(printed)==len(outline) and result['printed_toc_matches'] and not footer_bad and fonts_ok)
    results[kind]=result
(OUT/'navigation-summary.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
assert all(x['pass'] for x in results.values())
