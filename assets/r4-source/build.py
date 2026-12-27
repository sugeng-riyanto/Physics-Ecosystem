from pathlib import Path
import fitz, math, hashlib, json, shutil, datetime, sys, re
ROOT=Path.cwd(); R=ROOT/'r4'; OLD=ROOT/'tmp/pdfs'; OUT=R/'drive'; PROOF=R/'proofs'
OUT.mkdir(exist_ok=True); PROOF.mkdir(exist_ok=True)
RGB=lambda a: tuple(int(a[i:i+2],16)/255 for i in (0,2,4))
WHITE=RGB('F2FAFF'); CYAN=RGB('91D9FF'); DIM=RGB('9EB9CD')
DATE=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime("D:%Y%m%d%H%M%S+07'00'")
def c_line(page,a,b,col,w=1):page.draw_line(a,b,color=col,width=w,overlay=True)
def c_text(page,x,y,t,s,color=WHITE):page.insert_text((x,y),t,fontsize=s,color=color,fontname="helv",overlay=True)
def add_diagram(page,code,side_x,width):
    # Coordinates are proportional to single cover width; the artwork and its typesetting remain untouched.
    s=width/612.2835083
    if code=='9702':
        # An exact geometric Snell-law ray trace of a 60-degree flint-glass prism.
        # Angle convention: image x to right, y downward; incoming direction -20 degrees.
        # left/right outward normal angles are 210/-30; left inward normal +30.
        X=side_x+390*s; Y=70*s
        def P(x,y):return fitz.Point(X+x*s,Y+y*s)
        def L(a,b,c,w=0.9):c_line(page,P(*a),P(*b),c,w*s)
        def T(x,y,t,fs=7,color=WHITE):c_text(page,X+x*s,Y+y*s,t,fs*s,color)
        apex=(95,29); left=(60.36,89); right=(129.64,89)
        entry=(77.68,59)
        L(apex,left,CYAN,1.0);L(left,right,CYAN,1.0);L(right,apex,CYAN,1.0)
        inc=math.radians(-20)
        L((23,entry[1]-(entry[0]-23)*math.tan(inc)),entry,WHITE,1.2)
        # Right face y = 29 + sqrt(3)*(x-95).
        for n,c in [(1.662,RGB('FF7777')),(1.674,RGB('62DE97')),(1.698,RGB('BA95FF'))]:
            r1=math.asin(math.sin(math.radians(50))/n)
            th=math.radians(30)-r1
            tan=math.tan(th)
            x=(entry[1]-tan*entry[0]-29+math.sqrt(3)*95)/(math.sqrt(3)-tan)
            y=entry[1]+tan*(x-entry[0])
            i2=th+math.radians(30)
            e2=math.asin(n*math.sin(i2))
            theta=e2-math.radians(30)
            end=(169, y+math.tan(theta)*(169-x))
            L(entry,(x,y),c,.77); L((x,y),end,c,1.05)
            assert e2>0
        T(15,11,'PRISM DISPERSION',8,CYAN); T(15,22,'Flint glass | ray trace',7,DIM)
        T(10,95,'White light',6.7,DIM)
        T(118,121,'Red to violet',7,DIM)
    else:
        # A planar ball-and-stick model of H2O (not an actual scaled molecule).
        X=side_x+436*s; Y=242*s
        def P(x,y):return fitz.Point(X+x*s,Y+y*s)
        def T(x,y,t,fs=7,color=WHITE):c_text(page,X+x*s,Y+y*s,t,fs*s,color)
        O=(59,30); angle=104.5; radius=37
        H1=(O[0]-radius*math.sin(math.radians(angle/2)),O[1]+radius*math.cos(math.radians(angle/2)))
        H2=(O[0]+radius*math.sin(math.radians(angle/2)),O[1]+radius*math.cos(math.radians(angle/2)))
        # Orthographic Cycles render with PBR materials. Positions are in the same
        # coordinate system as the exact vector angle arc and labels.
        page.insert_image(fitz.Rect(P(18,15),P(100,70)),filename=str(R/'art'/'h2o-model.png'),overlay=True,keep_proportion=False)
        # Angle arc inside H-O-H, from 37.75 to 142.25 degrees.
        pts=[P(O[0]+18*math.cos(math.radians(a)),O[1]+18*math.sin(math.radians(a))) for a in [37.75+i*104.5/36 for i in range(37)]]
        page.draw_polyline(pts,color=CYAN,width=.65*s,overlay=True)
        T(55,32.5,'O',7); T(H1[0]-2.6,H1[1]+2.4,'H',6.5,RGB('12223B'));T(H2[0]-2.6,H2[1]+2.4,'H',6.5,RGB('12223B'))
        T(46,59,'104.5°',7,CYAN);T(18,9,'WATER MOLECULE',8,CYAN);T(21,77,'H2O | model, not to scale',7,DIM)
def original_text_preserved(old,new):
    # Overlay text is appended at end; source text remains verbatim.
    return old in new or all(t in new for t in old.splitlines())
def transparent_back_panel(doc,page):
    """Replace only the legacy solid back text block with a rounded translucent card.
    Coordinates are in the source cover's nominal A4 design space, shared by A4/B5/wrap.
    Text and row geometry are untouched; the full continuous artwork stays beneath.
    """
    # A single explicit PDF graphics state controls the fill and border opacity.
    ext=doc.xref_get_key(page.xref,"Resources/ExtGState")
    if ext[0]=="null":
        doc.xref_set_key(page.xref,"Resources/ExtGState","<</GSBackPanel<</Type/ExtGState/ca .55/CA .32>>>>")
    else:
        doc.xref_set_key(page.xref,"Resources/ExtGState/GSBackPanel","<</Type/ExtGState/ca .55/CA .32>>")
    x0,y0,x1,y1,r=26,329,570,824,19
    k=r*.5522847498
    path=(f"{x0+r} {y0} m {x1-r} {y0} l "
          f"{x1-r+k} {y0} {x1} {y0+r-k} {x1} {y0+r} c "
          f"{x1} {y1-r} l {x1} {y1-r+k} {x1-r+k} {y1} {x1-r} {y1} c "
          f"{x0+r} {y1} l {x0+r-k} {y1} {x0} {y1-r+k} {x0} {y1-r} c "
          f"{x0} {y0+r} l {x0} {y0+r-k} {x0+r-k} {y0} {x0+r} {y0} c h")
    panel=f"q /GSBackPanel gs .027 .10 .16 rg .43 .75 .79 RG .65 w {path} B Q".encode()
    found=0
    for stream in page.get_contents():
        b=doc.xref_stream(stream)
        b,n=re.subn(rb"n -[0-9.]+ 340\.1575 [0-9.]+ [0-9.]+ re f\*",panel,b,count=1)
        if n:
            found+=n
            # The old opaque panel's rectangular feather is obsolete.
            b,n2=re.subn(rb"q\s+[0-9.]+ 0 0 42\.51969 -[0-9.]+ 297\.6378 cm\s+/FormXob\.[a-f0-9]+ Do\s+Q",b"",b,count=1)
            assert n2==1
            doc.update_stream(stream,b)
    assert found==1
def add_publisher_logo(page,side,side_x,width):
    # Extracted verbatim from the authorized existing master title page.
    # Front: 54 pt; rear: 35 pt, to clear the existing disclaimer.
    sx=width/612.2835083; sy=page.rect.height/858.897583
    size=(54 if side==0 else 35)*min(sx,sy)
    right=side_x+width-29*sx; bottom=page.rect.height-15*sy
    r=fitz.Rect(right-size,bottom-size,right,bottom)
    assert r.x1<=page.trimbox.x1 and r.y1<=page.trimbox.y1
    page.insert_image(r,filename=str(R/'art'/'publisher-official-print.png'),overlay=True)
def cover_set(code):
    output_a4=None
    for src in sorted(OLD.glob(f'{code}*R2.pdf')):
        if 'Mobile' in src.name:continue
        dst=OUT/src.name.replace('R2.pdf','R4-Scientifically-Accurate.pdf')
        d=fitz.open(src); original=fitz.open(src)
        for k,p in enumerate(d):
            if code=='0893':
                for stream in p.get_contents():
                    b=d.xref_stream(stream)
                    b=b.replace(b'.027451 .113725 .176471 rg',b'.019608 .180392 .184314 rg')
                    b=re.sub(rb'q\s+[0-9.]+ 0 0 76\.53543 [-0-9.]+ [0-9.]+ cm\s+/FormXob\.[a-f0-9]+ Do\s+Q',b'',b)
                    d.update_stream(stream,b)
            large=[i for i in p.get_image_info(xrefs=True) if i['width']>100]
            if 'Wrap' in src.name:
                transparent_back_panel(d,p)
                assert len(large)==2
                # Eliminate the legacy one-point dark strip before the front
                # artwork; underlying rear pixels already cover the overlap.
                for stream in p.get_contents():
                    b=d.xref_stream(stream)
                    if b'585.7717 -9.503937 614.2835 860.8976 re f*' in b:
                        d.update_stream(stream,b.replace(b'585.7717 -9.503937 614.2835 860.8976 re f*',b'586.7717 -9.503937 613.2835 860.8976 re f*'))
                for i in sorted(large,key=lambda i:i['bbox'][0]):
                    side=1 if i['bbox'][0]<100 else 0
                    p.replace_image(i['xref'],filename=str(R/'art'/f'{code}-{side}.png'))
                    if side==0: add_diagram(p,code,i['bbox'][0],i['bbox'][2]-i['bbox'][0])
                    add_publisher_logo(p,side,i['bbox'][0],i['bbox'][2]-i['bbox'][0])
            else:
                if k==1:transparent_back_panel(d,p)
                assert len(large)==1
                p.replace_image(large[0]['xref'],filename=str(R/'art'/f'{code}-{k}.png'))
                if k==0:add_diagram(p,code,0,p.rect.width)
                add_publisher_logo(p,k,0,p.rect.width)
        meta=d.metadata
        meta['title']=(meta.get('title') or dst.stem)+' - R4 Scientifically Accurate Edition'
        meta['modDate']=DATE
        d.set_metadata(meta);d.save(dst,garbage=4,deflate=True);d.close()
        d=fitz.open(dst)
        for k,p in enumerate(d):
            assert original_text_preserved(original[k].get_text(),p.get_text()),(dst,k)
            assert all(getattr(p,b)==getattr(original[k],b) for b in ('rect','mediabox','cropbox','trimbox','bleedbox'))
            p.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(PROOF/f'{dst.stem}-{k+1}.png')
        d.close();original.close()
        print(dst.name,dst.stat().st_size,flush=True)
        if '-A4-' in dst.name:output_a4=dst
    src=next(OLD.glob(f'{code}*Mobile*R2.pdf'))
    dst=OUT/src.name.replace('R2.pdf','R4-Scientifically-Accurate.pdf')
    d=fitz.open(output_a4);old=fitz.open(src); mobile=fitz.open()
    for k,p in enumerate(d):
        target=old[k].rect; new=mobile.new_page(width=target.width,height=target.height)
        new.show_pdf_page(new.rect,d,k,clip=p.trimbox,keep_proportion=False)
    m=old.metadata;m['title']=(m.get('title') or dst.stem)+' - R4 Scientifically Accurate Edition';m['modDate']=DATE
    mobile.set_metadata(m); mobile.save(dst,garbage=4,deflate=True);mobile.close()
    check=fitz.open(dst)
    for k,p in enumerate(check):p.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(PROOF/f'{dst.stem}-{k+1}.png')
    check.close();old.close();d.close();print(dst.name,dst.stat().st_size,flush=True)
    return output_a4
def replace_cover(d,pidx,c,side):
    p=d[pidx]
    # Replace the visible page content in-place so existing bookmarks, named destinations,
    # page labels, links and object identity can remain intact.
    x=d.get_new_xref(); d.update_object(x,'<<>>'); d.update_stream(x,b'')
    p.set_contents(x)
    p.show_pdf_page(p.rect,c,side,clip=c[side].trimbox,keep_proportion=False,overlay=True)
def page_text_hash(p):return hashlib.sha256(p.get_text('text').encode()).hexdigest()
def page_render_hash(p):
    pix=p.get_pixmap(matrix=fitz.Matrix(.4,.4),alpha=False)
    return hashlib.sha256(pix.samples).hexdigest()
def update_book(code,a4):
    cover=fitz.open(a4)
    master=next(OLD.glob(f'{code}*Master*.pdf'))
    dest=OUT/master.name.replace('.pdf','-R4-Scientifically-Accurate.pdf')
    shutil.copyfile(master,dest)
    d=fitz.open(dest)
    before=fitz.open(master)
    assert len(d)==(370 if code=='9702' else 221)
    bookmarks=d.get_toc(simple=True); page_labels=d.get_page_labels()
    for side,idx in [(0,0),(1,len(d)-1)]:replace_cover(d,idx,cover,side)
    meta=d.metadata; meta['title']=(meta.get('title') or master.stem)+' - R4 cover revision'; meta['modDate']=DATE;d.set_metadata(meta)
    assert d.can_save_incrementally()
    d.save(dest,incremental=True,encryption=fitz.PDF_ENCRYPT_KEEP,deflate=True,deflate_images=True); d.close()
    orig=master.read_bytes(); updated=dest.read_bytes(); assert updated.startswith(orig)
    patch=updated[len(orig):]
    patchdir=R/'pages-repo'/'flipbook'/code/'r4-master';patchdir.mkdir(exist_ok=True)
    (patchdir/'cover-update.bin').write_bytes(patch)
    print('Incremental master patch',code,len(patch),flush=True)
    q=fitz.open(dest)
    assert len(q)==len(before) and q.get_toc(simple=True)==bookmarks and q.get_page_labels()==page_labels
    for i in range(1,len(q)-1):
        assert q[i].rect==before[i].rect
        assert page_text_hash(q[i])==page_text_hash(before[i]),(code,i,'text changed')
        assert page_render_hash(q[i])==page_render_hash(before[i]),(code,i,'render changed')
    for side,i in [(0,0),(1,len(q)-1)]:
        q[i].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(PROOF/f'{code}-master-{side}.png')
    print('MASTER verified interior pixel+text',code,len(q),dest.stat().st_size,flush=True)
    # Flipbook section files are read from the exact published repository versions.
    # Only their cover page is modified; other pages remain pixel/text-identical.
    for sec,side,expected in [('00-Front',0,8 if code=='9702' else 6),('99-End',1,5 if code=='9702' else 4)]:
        src=R/'source'/f'{code}-{sec}-Matter-Student.pdf'
        d=fitz.open(src); old=fitz.open(src); assert len(d)==expected
        idx=0 if side==0 else len(d)-1
        replace_cover(d,idx,cover,side)
        dst=R/'pages-repo'/'flipbook'/code/'pdfs'/src.name
        dst.parent.mkdir(parents=True,exist_ok=True)
        d.save(dst,garbage=3,deflate=True);d.close()
        b=fitz.open(dst)
        for i in range(len(b)):
            if i!=idx:
                assert page_text_hash(b[i])==page_text_hash(old[i]) and page_render_hash(b[i])==page_render_hash(old[i]),(code,sec,i)
        assert len(b)==len(old)
        b[idx].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(PROOF/f'{code}-{sec}-updated.png')
        b.close();old.close()
        print('SECTION verified',code,sec,flush=True)
    # Render exact front cover to existing thumbnail asset path.
    p=q[0]; root=R/'pages-repo'/'assets';root.mkdir(exist_ok=True)
    thumb=root/('al-9702-cover.png' if code=='9702' else 'checkpoint-0893-cover.png')
    p.get_pixmap(matrix=fitz.Matrix(1.05,1.05),alpha=False).save(thumb)
    # Maintain the current stable download link path, while Git and Drive hold prior revisions.
    mastername=master.name if code=='9702' else master.name.replace('v5.0','v1.0')
    # The original direct PDF remains available in GitHub as the archived base.
    # The public R4 viewer appends the validated incremental PDF update byte-for-byte.
    q.close();before.close();cover.close()
    return dest
if __name__=='__main__':
    for code in sys.argv[1:] or ['9702','0893']:
        a4=cover_set(code)
        update_book(code,a4)
