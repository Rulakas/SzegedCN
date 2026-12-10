#!/usr/bin/env python3
"""SzegedCN v6.4 geometry preflight. Install PyMuPDF: pip install pymupdf."""
import argparse
import json
import re
from pathlib import Path
import fitz


def color(rgb):
    return tuple(int(rgb[i:i+2], 16)/255 for i in (0, 2, 4))


def near(a, b):
    return a is not None and len(a) == 3 and max(abs(x-y) for x,y in zip(a,b)) <= .012


def check(path, palette='classic', margin=None):
    doc = fitz.open(path)
    primary = color('4747BA')
    secondary = color('8484D1' if palette == 'classic' else 'F0F0FA')
    results = {'file':Path(path).name, 'pages':len(doc), 'links':0,
               'full_width_chrome_pages':0,'plain_or_unrecognized_pages':0,
               'secondary_band_pages':[], 'page_numbers':[],
               'hard_flags':[], 'advisories':[], 'page_geometry':[]}
    for num,pg in enumerate(doc,1):
        w,h=pg.rect.width,pg.rect.height
        left=w*(margin if margin is not None else (.055 if w/h>1.5 else .075))
        right=w-left
        results['links']+=len(pg.get_links())
        bands=[]
        for d in pg.get_drawings():
            r=d['rect']; fill=d.get('fill')
            if r.width<.30*w or r.height<1: continue
            if near(fill, primary) and r.y0<h*.25:
                bands.append(('header',r))
            elif near(fill, secondary) and r.y0<h*.30:
                bands.append(('subheader',r))
            elif near(fill, primary) and r.y1>h*.85:
                bands.append(('footer',r))
        record={'page':num,'width_pt':round(w,3),'height_pt':round(h,3),'left_anchor_pt':round(left,3),
                'right_anchor_pt':round(right,3),'bands':{}}
        if bands:
            for kind,r in bands:
                record['bands'][kind]={'x0':round(r.x0,3),'x1':round(r.x1,3),'y0':round(r.y0,3),'y1':round(r.y1,3)}
                if abs(r.x0)>.25 or abs(r.x1-w)>.25:
                    results['hard_flags'].append({'page':num,'type':'non_full_width_band','band':kind})
            if {'header','footer'} <= set(record['bands']) and all(abs(r.x0)<=.25 and abs(r.x1-w)<=.25 for _,r in bands):
                results['full_width_chrome_pages']+=1
            elif not {'header','footer'} <= set(record['bands']):
                results['hard_flags'].append({'page':num,'type':'partial_chrome','bands':list(record['bands'])})
            if 'subheader' in record['bands']:
                results['secondary_band_pages'].append(num)
        else:
            results['plain_or_unrecognized_pages']+=1
        for b in pg.get_text('dict')['blocks']:
            if b.get('type')!=0: continue
            lines=[]
            for l in b['lines']:
                s=''.join(sp['text'] for sp in l['spans']).strip()
                if not s: continue
                x0,y0,x1,y1=l['bbox']
                if x0<-.5 or y0<-.5 or x1>w+.5 or y1>h+.5:
                    results['hard_flags'].append({'page':num,'type':'text_outside_page','text':s,'bbox':list(l['bbox'])})
                for kind,r in bands:
                    if y0>=r.y0-.5 and y1<=r.y1+.5:
                        if min(y0-r.y0,r.y1-y1)<.5:
                            results['advisories'].append({'page':num,'type':'low_band_text_padding','band':kind,'text':s})
                        break
                footer=record['bands'].get('footer')
                if footer and y0>=footer['y0']-.5 and y1<=footer['y1']+.5 and re.fullmatch(r'\d+\s*/\s*\d+',s):
                    record['frame_number']=s
                    record['number_right_delta_pt']=round(x1-right,4)
                    results['page_numbers'].append({'page':num,'text':s,'right_delta_pt':round(x1-right,4)})
                    if abs(x1-right)>.5:
                        results['hard_flags'].append({'page':num,'type':'page_number_off_grid','text':s,'delta_pt':round(x1-right,4)})
                lines.append((s,x1-x0))
            # Only flag very short last lines within a multi-line PDF text block.
            # PDF block boundaries are heuristic, so this is advisory, not a failure.
            if len(lines)>1 and len(lines[-1][0])<=4 and max(v for _,v in lines[:-1])>w*.25 and lines[-1][1]<.18*max(v for _,v in lines[:-1]):
                results['advisories'].append({'page':num,'type':'possible_runt_line','text':lines[-1][0]})
        results['page_geometry'].append(record)
    return results

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pdf')
    ap.add_argument('--palette',choices=['classic','legacy'],default='classic')
    ap.add_argument('--margin',type=float,help='custom horizontal margin ratio, e.g. .075')
    ap.add_argument('--json',dest='output')
    a=ap.parse_args(); result=check(a.pdf,a.palette,a.margin)
    if a.output: Path(a.output).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='page_geometry'},ensure_ascii=False,indent=2))
    raise SystemExit(bool(result['hard_flags']))
