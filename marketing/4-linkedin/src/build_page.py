import re, html, base64, pathlib
d=pathlib.Path(__file__).resolve().parent.parent
md=(d/'linkedin-kit.md').read_text()
def b64(n): return 'data:image/png;base64,'+base64.b64encode((d/n).read_bytes()).decode()
def inline(s):
    s=html.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'`(.+?)`',r'<code>\1</code>',s)
    return s
def blocks(text):
    out=[];lst=None
    for para in re.split(r'\n\s*\n',text.strip()):
        lines=para.split('\n')
        if all(re.match(r'\s*([-•]|\d+\.)\s',l) for l in lines):
            tag='ol' if re.match(r'\s*\d+\.',lines[0]) else 'ul'
            out.append(f'<{tag}>'+''.join('<li>'+inline(re.sub(r'^\s*([-•]|\d+\.)\s+','',l))+'</li>' for l in lines)+f'</{tag}>')
        else:
            out.append('<p>'+'<br>'.join(inline(l) for l in lines)+'</p>')
    return ''.join(out)
def plain(text):
    t=re.sub(r'\*\*(.+?)\*\*',r'\1',text.strip()); return re.sub(r'`(.+?)`',r'\1',t)
copy_ids=[]; n=[0]
def copybox(label,text,extra=''):
    n[0]+=1; i=f'c{n[0]}'
    return (f'<section class="card"><div class="ch"><h3>{html.escape(label)}</h3>'
            f'<button class="cp" data-t="{i}">Copy</button></div>'
            f'<div class="body">{blocks(text)}</div>{extra}'
            f'<textarea hidden id="{i}">{html.escape(plain(text))}</textarea></section>')
def info(label,text):
    return f'<section class="card info"><h3>{html.escape(label)}</h3><div class="body">{blocks(text)}</div></section>'
parts=re.split(r'\n## ',md)
intro=parts[0]
rule=re.search(r'\*\*Wording rules.*',intro).group(0)
navs=[];secs=[]
for p in parts[1:]:
    title,body=p.split('\n',1)
    body=body.replace('\n---','')
    sid=re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')
    short=re.sub(r'^\d+\.\s*','',title).split(' (')[0]
    navs.append(f'<a href="#{sid}">{html.escape(short)}</a>')
    subs=re.split(r'\n### ',body)
    lead=subs[0].strip()
    h=f'<h2 id="{sid}">{html.escape(title)}</h2>'
    if lead: h+=f'<div class="lead">{blocks(lead)}</div>'
    for s in subs[1:]:
        st,sb=s.split('\n',1); sb=sb.strip()
        if st.startswith('Headline'):
            for o in re.findall(r'\*\*(Option \w)\*\*\n(.+)',sb):
                h+=copybox('Headline '+o[0],o[1],f'<div class="meta">{len(o[1])} / 220 characters</div>')
        elif st.startswith('Week'):
            txt,rest=sb.split('**Photo:**',1)
            photo,tags=rest.split('**Hashtags:**')
            words=len(txt.split())
            full=txt.strip()+'\n\n'+tags.strip()
            extra=(f'<div class="tags">{html.escape(tags.strip())}</div>'
                   f'<div class="photo"><strong>Photo idea:</strong> {inline(photo.strip())}</div>'
                   f'<div class="meta">{words} words · Copy includes the hashtags</div>')
            n[0]+=1;i=f'c{n[0]}'
            h+=(f'<section class="card post"><div class="ch"><h3>{html.escape(st)}</h3><button class="cp" data-t="{i}">Copy</button></div>'
                f'<div class="body">{blocks(txt)}</div>{extra}<textarea hidden id="{i}">{html.escape(plain(full))}</textarea></section>')
        elif 'banner' in st.lower():
            img='banner-personal-1584x396.png' if 'Personal' in st else None
            h+=info(st,sb)+(f'<img class="ban" src="{b64(img)}" alt="Personal LinkedIn banner, 1584 by 396">' if img else '')
        elif st.startswith(('About','Tagline','Experience')):
            meta=f'<div class="meta">{len(plain(sb))} characters</div>' if not st.startswith('Experience') else ''
            h+=copybox(st.split(' (')[0],sb,meta)
        elif st.startswith('Page details'):
            h+=info(st,sb)+f'<img class="ban" src="{b64("banner-company-1128x191.png")}" alt="Company LinkedIn banner, 1128 by 191">'
        else:
            h+=info(st.split(' (')[0],sb)
    secs.append(h)
tpl=(d/'src'/'page-template.html').read_text()
out=tpl.replace('{{RULE}}',inline(rule)).replace('{{NAV}}',''.join(navs)).replace('{{BODY}}',''.join(secs))
(d/'linkedin-kit.html').write_text(out)
print('ok',len(out))
