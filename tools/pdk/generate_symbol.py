"""Generate an EDA-neutral SVG pin diagram from a logical terminal list."""
import argparse,json
from pathlib import Path
def render(symbol):
    terms=symbol["terminals"]
    w,h=520,max(240,70+len(terms)*28)
    lines=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
      '<rect x="170" y="25" width="180" height="'+str(h-50)+'" rx="8" fill="white" stroke="black" stroke-width="2"/>',
      '<text x="260" y="48" text-anchor="middle" font-family="sans-serif" font-size="13">INCFAB CFET</text>']
    for i,t in enumerate(terms):
        y=75+i*27
        if i%2==0:
            lines += [f'<path d="M 90 {y} H 170" stroke="black"/>',f'<text x="82" y="{y+4}" text-anchor="end" font-size="12">{t["name"]}</text>']
        else:
            lines += [f'<path d="M 350 {y} H 430" stroke="black"/>',f'<text x="438" y="{y+4}" font-size="12">{t["name"]}</text>']
    lines.append("</svg>")
    return "\n".join(lines)
def main():
    p=argparse.ArgumentParser();p.add_argument("terminal_map");p.add_argument("output");a=p.parse_args()
    obj=json.loads(Path(a.terminal_map).read_text(encoding="utf-8"))
    Path(a.output).write_text(render(obj),encoding="utf-8")
if __name__=="__main__":main()
