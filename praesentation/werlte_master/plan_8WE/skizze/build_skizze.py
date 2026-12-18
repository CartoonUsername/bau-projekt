import sys,zipfile,re,shutil
sys.path.insert(0,"/home/user/bau-projekt/praesentation/werlte_master/plan_8WE/deck")
from ui import *
BASE="/home/user/bau-projekt/praesentation/werlte_master/plan_8WE/skizze/"
OUT=BASE+"Skizze_Lageplan_Ansichten_Anlage-Interessenbekundung_Baufeld3.pptx"
IM=BASE+"bilder/"
FOOT="Skizzierung des geplanten Vorhabens · Anlage zur Interessenbekundung Neue Mitte Werlte, Baufeld 3 · Stand Dezember 2026"
ACC="1F5F6B"; DK="1E2226"; MID="6B7378"
d=Deck()
def page_b(section,title,source=None):
    sl=d.blank("FFFFFF"); rect(sl,0,0,13.333,0.12,INK)
    tx(sl,0.7,0.42,9,0.3,section.upper(),size=11,color=GOLD,bold=True)
    tx(sl,0.7,0.72,11.9,1.1,title,size=26,color=INK,font=HF,line=0.95)
    ln=sl.shapes.add_connector(1,Inches(0.7),Inches(7.0),Inches(12.63),Inches(7.0)); ln.line.color.rgb=C(LINE); ln.line.width=Pt(0.5)
    tx(sl,0.7,7.1,10.5,0.25,FOOT,size=9,color=GREY); tx(sl,11.6,7.1,1.03,0.25,str(d.n),size=9,color=GREY,align=PP_ALIGN.RIGHT)
    if source: tx(sl,0.7,6.68,11.9,0.25,source,size=9,color=GREY)
    return sl
def box(sl,x,y,w,h,fill,line=None,lw=0.75):
    r=rect(sl,x,y,w,h,fill,line); 
    if line: r.line.width=Pt(lw)
    return r
def lab(sl,x,y,w,h,t,size=12,color=INK,bold=False,al=PP_ALIGN.CENTER):
    tx(sl,x,y,w,h,t,size=size,color=color,bold=bold,align=al,anchor=MSO_ANCHOR.MIDDLE,space=0)
def hline(sl,x1,y1,x2,y2,color=DK,w=0.75,dash=False):
    c=sl.shapes.add_connector(1,Inches(x1),Inches(y1),Inches(x2),Inches(y2)); c.line.color.rgb=C(color); c.line.width=Pt(w)
    if dash:
        ln=c.line._get_or_add_ln(); pd=etree.SubElement(ln,qn("a:prstDash")); pd.set("val","dash")
    return c
VIS="Visualisierungen (KI-gestützt) zur Orientierung, Dachform und Maße folgen mit der Planung und der Abstimmung mit der Stadt."
# 1 Titel
sl=d.blank("FFFFFF"); img(sl,IM+"eingang_abend.jpg",5.3,0,8.033,7.5); rect(sl,0,0,5.3,7.5,INK)
tx(sl,0.7,0.9,4.3,0.3,"NEUE MITTE WERLTE · BAUFELD 3",size=11,color=GOLD,bold=True)
tx(sl,0.7,1.9,4.4,2.4,"Skizze des geplanten Vorhabens",size=34,color=WHITE,font=HF,line=0.95)
tx(sl,0.7,3.9,4.2,0.9,"Lageplan, Grundrisse und Ansichten (schematisch)",size=16,color="D8D8D2")
tx(sl,0.7,5.0,4.2,0.9,"Anlage zur Interessenbekundung für den Erwerb eines Grundstücks zum Bau eines Wohn- und Geschäftshauses",size=11,color="B8B8B2")
tx(sl,0.7,6.2,4.3,0.9,["Interessent: Baschar, Jaber","Partner: Baschar, Bessam / Baschar, Daniel","Stand Dezember 2026"],size=10,color="B8B8B2",space=2)
# 2 Lageplan
sl=page_b("Lageplan","Lageplan: Baukörper auf Flurstück 59/1 (MI 3), Bebauungsplan Nr. 123","Schematisch, nicht maßstäblich genau. Flurstück ca. 42 × 23 m und Baufenster ca. 28 × 16 m aus dem Plan abgegriffen, nicht vermessen, ANNAHME. Der Baukörper überschreitet die Baugrenze und braucht eine Abstimmung mit der Stadt.")
S=0.17; X0,Y0=1.0,2.45
def P(x,y,w,h,fill,line=None,lw=0.75): return box(sl,X0+x*S,Y0+y*S,w*S,h*S,fill,line,lw)
P(-1,-2.2,44.3,2.2,"F2C94C"); lab(sl,X0-S,Y0-2.2*S,44.3*S,2.2*S,"Planstraße (Nord)",size=10)
P(0,0,42.3,22.7,"FFFFFF","6B7378",1.0)
P(0,0,42.3,3,"E6D9B8"); P(37.7,0,4.6,22.7,"E6D9B8"); P(0,18.9,42.3,3.8,"E6D9B8")
P(0,0,10,22.7,"E6D9B8"); lab(sl,X0,Y0+9*S,10*S,4*S,["10 m","Baumreihe"],size=9,color=MID)
P(8.85,2.4,30,18,"3A444A","1E2226",1.0); lab(sl,X0+8.85*S,Y0+2.4*S,30*S,18*S,["Baukörper 30 × 18 m = 540 m²","Gastro EG · Wohnen OG"],size=12,color=WHITE)
P(10,3,27.7,15.9,None,"7FD6E3",2.25)
tx(sl,X0+10.5*S,Y0+3.2*S,3.0,0.2,"Baufenster ca. 28 × 16 m = 440 m²",size=9,color="FFFFFF")
P(2,6,6,11,"CFE5EC","5B8EA3",1.0); lab(sl,X0+2*S,Y0+6*S,6*S,11*S,["Winter-","bereich"],size=8)
tx(sl,X0,Y0+22.7*S+0.05,3.5,0.2,"Marktstraße (West)",size=9,color=GREY)
hline(sl,12.35,2.1,12.35,1.7,DK,1.5); tx(sl,12.25,1.35,0.3,0.3,"N",size=14,bold=True)
hline(sl,X0+20*S,6.4,X0+30*S,6.4,DK,2); tx(sl,X0+20*S,6.43,1.2,0.2,"10 m",size=9,color=GREY)
for i_,(a,b) in enumerate([("540 m²","Baukörper (30 × 18 m), das Baufenster hat ca. 440 m²"),("ca. 0,56","GRZ bei ca. 960 m² Grundstück (ANNAHME), zulässig 0,6"),("II–III","Vollgeschosse, TH 9,80 m, H 15,00 m, offene Bauweise")]):
    kpi(sl,9.4,2.3+i_*1.3,3.2,a,b,GREEN)
# 3 Lage im B-Plan
sl=page_b("Lageplan","Lage im Bebauungsplan: Mischgebiet MI 3, Flurstück 59/1","Quelle: Stadt Werlte, B-Plan Nr. 123 „Ehemalige Grundschule“, rechtskräftig seit 14.04.2023. Der Entwurf der 1. Änderung (Stand 25.09.2026) betrifft nach unserer Lesart das Gebiet nördlich der Planstraße, nicht MI 3 (bei der Stadt bestätigen).")
img(sl,"/home/user/bau-projekt/praesentation/werlte_master/quellen_stadt/amtliche_unterlagen_sgwerlte/Ausschnitt_MI3_Flurstueck_59-1_BPlan123_2023-01.png",0.7,1.95,6.2,4.6)
table(sl,7.2,1.95,5.43,[["Festsetzung MI 3","Wert"],["Grundflächenzahl GRZ","0,6"],["Vollgeschosse","II–III"],["Traufhöhe TH","9,80 m"],["Gebäudehöhe H","15,00 m"],["Sockelhöhe SH","0,30 m"],["Bauweise","offen"],["Dach","Hauptdach ≥ 38°, Wintergärten bis 70 m² ausgenommen"]],[2.6,2.83],size=12,rh=0.5,align=["l","l"])
# 4 Grundriss EG
def plan_slide(title,src,zones,items,ext=None):
    sl=page_b("Grundriss",title,src)
    SC=0.235; X0=0.7+6*SC*0+ (6*SC if ext else 0); Y0=2.2
    return sl,SC,X0,Y0
sl=page_b("Grundriss","Erdgeschoss: Gastro mit Winterbereich, Treppenhaus zum Wohnen","Schematisch, Norden oben. Flächen und Maße ANNAHME (Außenwand 0,45 m). Gastro brutto 461 m², netto ca. 419 m².")
SC=0.23; X0,Y0=0.7+6*SC,2.2
def Z(x0,y0,x1,y1,fill,lines_,fc=INK,size=13,line=WHITE):
    box(sl,X0+x0*SC,Y0+y0*SC,(x1-x0)*SC,(y1-y0)*SC,fill,line); lab(sl,X0+x0*SC,Y0+y0*SC,(x1-x0)*SC,(y1-y0)*SC,lines_,size=size,color=fc)
Z(-6,3.5,0,14.5,"CFE5EC",["Winter-","bereich","ca. 63 m²"],size=11,line="5B8EA3")
Z(0,0,4.4,18,"9CA5AA",["Treppe","Aufzug","Wohnen"],size=11)
Z(4.4,0,22,15.9,"E1E5E7",["Gastraum","267 m² netto","ca. 80 Plätze"],size=18)
Z(22,0,30,4.4,"C5D1D6",["Lounge","29 m²"])
Z(22,4.4,30,8.1,"3A444A",["Bar","27 m²"],fc=WHITE)
Z(22,8.1,30,12.35,"B2C0C7",["Séparée","31 m²"])
Z(22,12.35,30,18,"D6DADC",["Küche","Lager","38 m²"],size=12)
Z(4.4,15.9,22,18,"D6DADC",["WC · Garderobe · Lager 27 m²"],size=11)
# Eingänge
for xx,t in [(13,"Eingang Gastro"),(1.0,"Eingang Wohnen")]:
    box(sl,X0+xx*SC-0.2,Y0-0.07,0.4,0.14,ACC); tx(sl,X0+xx*SC-0.7,Y0-0.32,1.4,0.2,t,size=9,color=ACC,align=PP_ALIGN.CENTER)
tx(sl,9.2,2.2,3.4,3.9,[{"t":"Raumliste","bold":True,"size":14,"color":ACC},"Gastraum, Fenstertische und Stehtische: ca. 104 Plätze","Lounge: 14 Plätze","Bar mit Backbar: 10 Hocker","Séparée: 20 Plätze","Küche, Lager, WC, Garderobe","Winterbereich außen: bis 40 Plätze","Gesamt innen ca. 150 Plätze"],size=12,space=6)
# 5 Grundriss OG
sl=page_b("Grundriss","1. Obergeschoss: fünf Wohnungen mit Balkon","Schematisch, Norden oben. Wohnflächen ANNAHME (ca. 83 m² je Wohnung), Balkone nicht eingezeichnet. Erschließung über Treppenhaus und Aufzug am Westende.")
SC=0.22; X0,Y0=0.7,2.2
box(sl,X0,Y0,4.4*SC,18*SC,"9CA5AA","FFFFFF"); lab(sl,X0,Y0,4.4*SC,18*SC,["Treppe","Aufzug"],size=12)
cols=["E1E5E7","D6DADC"]
for i in range(5):
    x=4.4+i*5.12; box(sl,X0+x*SC,Y0,5.12*SC,18*SC,cols[i%2],"FFFFFF"); lab(sl,X0+x*SC,Y0,5.12*SC,18*SC,[f"Wohnung {i+1}","ca. 83 m²","2–3 Zimmer"],size=13)
tx(sl,X0,Y0+18*SC+0.1,9.2,0.5,"Je Wohnung ca. 5,1 × 18 m (Achsmaß), Zimmer nach Norden (Platzseite) und Süden.",size=11,color=GREY)
tx(sl,8.6,2.2,4.0,3.5,[{"t":"1. OG","bold":True,"size":14,"color":ACC},"5 Wohnungen","Summe Wohnfläche ca. 415 m²","Zwei Geschosse, Traufhöhe 6,50 m (zulässig bis 9,80 m)"],size=12,space=6)
# 6 Staffel
sl=page_b("Grundriss","Staffelgeschoss in Holz: drei große Wohnungen mit Dachterrasse","Schematisch, Norden oben. Rücksprung 0,8 m, Maße ANNAHME. Als drittes Vollgeschoss im Rahmen von II–III.")
box(sl,X0,Y0,30*SC,18*SC,"EEF0F1","1E2226",1.0)
box(sl,X0+0.8*SC,Y0+0.8*SC,28.4*SC,16.4*SC,"FFFFFF","6B7378")
box(sl,X0+0.8*SC,Y0+0.8*SC,4.4*SC,16.4*SC,"9CA5AA","FFFFFF"); lab(sl,X0+0.8*SC,Y0+0.8*SC,4.4*SC,16.4*SC,["Treppe","Aufzug"],size=11)
w=(28.4-4.4)/3
for i in range(3):
    x=0.8+4.4+i*w; box(sl,X0+x*SC,Y0+0.8*SC,w*SC,16.4*SC,["E1E5E7","D6DADC","E1E5E7"][i],"FFFFFF"); lab(sl,X0+x*SC,Y0+0.8*SC,w*SC,16.4*SC,[f"Wohnung {i+6}","ca. 103 m²","3–4 Zimmer"],size=13)
tx(sl,X0,Y0+18*SC+0.1,9.2,0.5,"Dachterrasse umlaufend (äußerer Streifen, ca. 72 m²), Holzbauweise mit Klinker im Sockel.",size=11,color=GREY)
tx(sl,8.6,2.2,4.0,3.5,[{"t":"Staffelgeschoss","bold":True,"size":14,"color":ACC},"3 Wohnungen","Summe ca. 310 m²","Gesamthöhe ca. 9,90 m (ANNAHME), zulässig H 15,00 m"],size=12,space=6)
# 7 Ansicht Nord
sl=page_b("Ansichten","Ansicht Nord (Platzseite): verglaste Gastro, Klinker, Holz-Staffel","Schematisch, nicht maßstäblich genau. Höhenlinien nach B-Plan MI 3 (Traufhöhe 9,80 m, Gebäudehöhe 15,00 m). Dachform mit der Stadt abzustimmen.")
s=0.28; XA=0.9; G=6.25
def E(x,y,w,h,fill,line=None,lw=0.5): return box(sl,XA+x*s,G-(y+h)*s,w*s,h*s,fill,line,lw)
E(0,0,30,3.5,"CFE5EC","1E2226",0.75)
for k in range(13): hline(sl,XA+k*2.5*s,G-3.5*s,XA+k*2.5*s,G,"1E2226",0.75)
E(0,3.5,30,3.0,"7B4A3F","1E2226")
for k in range(12): E(1+k*2.5,4.3,1.4,1.7,"CFE5EC","1E2226")
E(0.8,6.5,28.4,3.4,"B58B5A","1E2226")
for k in range(9): E(2+k*3.0,7.3,1.9,1.8,"CFE5EC","1E2226")
E(-0.3,9.9,30.6,0.25,"3A444A")
E(2,3.5,26,0.15,"3A444A")
hline(sl,XA-0.4,G,XA+30*s+0.4,G,DK,1.5)
for yy,t in [(9.8,"TH 9,80 m"),(15.0,"H 15,00 m")]:
    hline(sl,XA-0.4,G-yy*s,XA+30*s+0.4,G-yy*s,ACC,1.0,True); tx(sl,XA+30*s+0.5,G-yy*s-0.1,1.8,0.25,t,size=9,color=ACC)
tx(sl,XA+30*s+0.5,G-9.9*s-0.1,1.8,0.25,"ca. 9,90 m",size=9,color=GREY)
tx(sl,XA,G+0.1,9,0.3,"Erdgeschoss 3,50 m, Obergeschoss 3,00 m, Staffelgeschoss 3,40 m · Flachdach · ANNAHME",size=10,color=GREY)
# 8 Ansicht West
sl=page_b("Ansichten","Ansicht West: Wohneingang am Treppenhaus, Winterbereich davor","Schematisch, nicht maßstäblich genau. Höhenlinien nach B-Plan MI 3. Maße ANNAHME.")
XA=1.2
E(0,0,18,3.5,"CFE5EC","1E2226",0.75); E(0,3.5,18,3.0,"7B4A3F","1E2226")
for k in range(6): E(1+k*2.9,4.3,1.4,1.7,"CFE5EC","1E2226")
E(0.8,6.5,16.4,3.4,"B58B5A","1E2226")
for k in range(5): E(2+k*3.0,7.3,1.9,1.8,"CFE5EC","1E2226")
E(-0.3,9.9,18.6,0.25,"3A444A")
E(1,0,2.6,2.4,"1E2226"); 
E(5.5,0,11,3.0,"E8F2F5","5B8EA3",1.0); E(5.3,3.0,11.4,0.2,"3A444A")
hline(sl,XA-0.4,G,XA+18*s+0.4,G,DK,1.5)
for yy,t in [(9.8,"TH 9,80 m"),(15.0,"H 15,00 m")]:
    hline(sl,XA-0.4,G-yy*s,XA+18*s+0.4,G-yy*s,ACC,1.0,True); tx(sl,XA+18*s+0.5,G-yy*s-0.1,1.8,0.25,t,size=9,color=ACC)
tx(sl,XA+0.2,G+0.1,3.5,0.3,"Eingang Wohnen",size=10,color=GREY); tx(sl,XA+5.5*s,G+0.1,3.5,0.3,"Winterbereich ca. 6 × 11 m",size=10,color=GREY)
tx(sl,9.0,2.3,3.6,3.0,[{"t":"Zugänge","bold":True,"size":14,"color":ACC},"Wohnen: eigener Eingang am Westende mit Treppenhaus und Aufzug, getrennt von der Gastro.","Gastro: Eingang auf der Platzseite im Norden."],size=12,space=6)
# 9,10 Visualisierungen
sl=page_b("Visualisierung","So könnte das Haus am Marktplatz aussehen",VIS+" Das Bild zeigt ein Flachdach.")
img(sl,IM+"eingang_abend.jpg",0.7,1.95,11.93,4.55)
sl=page_b("Visualisierung","Außenbereich und Winterbereich bei Tag",VIS)
img(sl,IM+"terrasse_tag.jpg",0.7,1.95,5.9,4.45); img(sl,IM+"ecke_aussen.jpg",6.73,1.95,5.9,4.45)
# 11 Abstimmung
sl=page_b("Abstimmungsbedarf","Wo das Vorhaben vom Bebauungsplan abweicht und was wir mit der Stadt klären möchten","Keine Aussage zur Zulässigkeit. Grundlage: B-Plan Nr. 123, MI 3 (rechtskräftig seit 14.04.2023). Der Entwurf der 1. Änderung wird nach unserer Lesart für MI 3 nicht angewendet (bestätigen lassen).")
table(sl,0.7,1.95,11.93,[["Punkt","B-Plan MI 3","Vorhaben (Skizze)","Frage an die Stadt"],["Baugrenze","Baufenster ca. 28 × 16 m (440 m²)","Baukörper 30 × 18 m (540 m²)","Befreiung oder Anpassung der Baugrenze?"],["Dachform","Hauptdach ≥ 38°","Flachdach mit Staffelgeschoss","Befreiung für Flachdach?"],["Geschosse und Höhe","II–III, TH 9,80 m, H 15,00 m","EG, OG, Staffel, ca. 9,90 m","Staffel als drittes Vollgeschoss in Ordnung?"],["Winterbereich","Wintergärten bis 70 m² von der Dachneigung ausgenommen","ca. 66 m² im 10-m-Streifen vor der Baugrenze","Lage außerhalb der Baugrenze zulässig?"],["Stellplätze","Satzung der Stadt, GRZ II bis 0,8","wenige auf dem Grundstück","Mitnutzung der öffentlichen Parkfläche oder Ablöse?"],["Fassade","Klinker, Holz/Metall bis 1/2","Klinker, Holz-Staffel, Glas im EG","Glasanteil im EG in Ordnung?"],["1. Änderung","Entwurf, Ratsbeschluss im Dezember","MI 3 nach unserer Lesart nicht betroffen","Bitte bestätigen"]],[1.8,3.2,3.2,3.73],size=11,rh=0.55,align=["l","l","l","l"])
d.prs.save(OUT); print("slides",d.n)
MAP={"3A3530":"1E2226","C08A5B":"1F5F6B","6E7B5E":"1F5F6B","B5654A":"4A5359","7A726A":"6B7378","EBE1D3":"EEF0F1","D8CCBC":"CBD0D3","F6F1E9":"FFFFFF"}
tmp=OUT+".tmp"
with zipfile.ZipFile(OUT) as zi, zipfile.ZipFile(tmp,"w",zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        data=zi.read(it.filename)
        if it.filename.endswith(".xml"):
            t=data.decode("utf8")
            t=re.sub(r'(srgbClr val=")([0-9A-Fa-f]{6})',lambda m:m.group(1)+MAP.get(m.group(2).upper(),m.group(2)),t)
            t=t.replace('typeface="Calibri"','typeface="Arial"').replace('typeface="Cambria"','typeface="Arial"')
            data=t.encode("utf8")
        zo.writestr(it,data)
shutil.move(tmp,OUT)
