"""Unify a/b major-river selection in the delivered v7 SVG without redrawing geography."""
from pathlib import Path
import argparse,copy,hashlib,json,xml.etree.ElementTree as ET

SVG='http://www.w3.org/2000/svg'
ET.register_namespace('',SVG)
ET.register_namespace('xlink','http://www.w3.org/1999/xlink')

def sha(node):
    return hashlib.sha256(ET.tostring(node)).hexdigest()

def process(source,out):
    if hashlib.sha256(source.read_bytes()).hexdigest()!='164c16d17b2a89a06d8e360d2038c9fe10c82fbb7011c17f8fc0482696dfbb18':
        raise ValueError('Input is not the verified delivered v7 SVG. Refusing to change it.')
    tree=ET.parse(source);root=tree.getroot()
    find=lambda id:next(n for n in root.iter() if n.get('id')==id)
    a=find('axes_1_reprojected');b=find('axes_2_reprojected');c=find('axes_4')
    before_c=sha(c);before_a=sha(a)
    blue=lambda n:[q for q in n.iter() if q.tag==f'{{{SVG}}}path' and q.get('stroke')=='#3996b2']
    ap=blue(a);bp=blue(b)
    if len(ap)!=10 or len(bp)!=18:
        raise ValueError('Expected original v7 river geometry; input differs. Refusing index-based changes.')
    # Natural Earth record order confirmed from inverse geographic coordinates.
    names=['Huai River']*2+['Yellow River']*3+['Amur River']*6+['Yellow River']*2+['Yangtze River']*5
    removed=[];parents={child:parent for parent in b.iter() for child in parent}
    for p,name in zip(bp,names):
        if name not in {'Yellow River','Yangtze River'}:
            removed.append(copy.deepcopy(p));parents[p].remove(p)
        else:
            p.set('data-river',name)
    assert len(blue(b))==10 and sha(a)==before_a and sha(c)==before_c
    # Deliver a/b only: the c boundary repair remains pending original teacher inputs.
    fig=find('figure_1')
    for child in list(fig):
        if child.get('id')=='C_layout_translation_only':fig.remove(child)
    root.set('viewBox','115 0 600 255');root.set('width','600pt');root.set('height','255pt')
    bg=find('patch_1')
    for rect in bg:rect.set('height','255')
    out.mkdir(parents=True,exist_ok=True)
    tree.write(out/'Fujian_AB_rivers_unified.svg',encoding='utf-8',xml_declaration=True)
    mask=ET.Element(f'{{{SVG}}}svg',{'viewBox':'115 0 600 255','width':'600pt','height':'255pt'})
    defs=ET.SubElement(mask,f'{{{SVG}}}defs');clip=ET.SubElement(defs,f'{{{SVG}}}clipPath',{'id':'clip'})
    ET.SubElement(clip,f'{{{SVG}}}rect',{'x':'378.3','y':'25.7','width':'298.4','height':'218.6'})
    group=ET.SubElement(mask,f'{{{SVG}}}g',{'clip-path':'url(#clip)'})
    for p in removed:
        ET.SubElement(group,f'{{{SVG}}}path',{'d':p.get('d'),'fill':'none','stroke':'white','stroke-width':'1.8','stroke-linecap':'round','stroke-linejoin':'round'})
    ET.ElementTree(mask).write(out/'removed_rivers_mask.svg',encoding='utf-8',xml_declaration=True)
    report={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'a_original_segments':10,'b_original_segments':18,'b_removed':{'Huai River':2,'Amur River':6},'b_final_segments':10,'final_rivers':['Yangtze River','Yellow River'],'a_svg_unchanged':True,'c_svg_unchanged_before_cropping':True,'note':'Segment counts are not river counts. Only a/b are delivered; full c requires original teacher source restoration.'}
    (out/'river_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,default=Path('inputs/Fujian_ABC_v7.svg'));p.add_argument('--output',type=Path,default=Path('outputs'));args=p.parse_args();process(args.input,args.output)
