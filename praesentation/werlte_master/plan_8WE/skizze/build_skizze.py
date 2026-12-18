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
sl=page_b("Lageplan","Lageplan: Baukörper im Baufenster der 1. Änderung des B-Plans Nr. 123","Schematisch, nicht maßstäblich genau. Baufenster (ca. 52 × 21 m) aus dem Entwurf der 1. Änderung abgegriffen, nicht vermessen, ANNAHME. Lage von Eingängen, Stellplätzen und Platzseite bei der Stadt zu klären.")
S=0.14; X0,Y0=1.4,2.5   # m -> in ; Baufenster oben links
def P(x,y,w,h,fill,line=None,lw=0.75): return box(sl,X0+x*S,Y0+y*S,w*S,h*S,fill,line,lw)
P(-5,-3.2,62,3.2,"E8EBE6"); lab(sl,X0-5*S,Y0-3.2*S,62*S,3.2*S,"3 m nicht überbaubare Fläche · dahinter öffentliche Parkfläche (P)",size=10,color=MID)
P(-5,21,62,3.0,"E8EBE6"); lab(sl,X0-5*S,Y0+21*S,62*S,3*S,"3 m nicht überbaubar · Straßenverkehrsfläche (Planstraße, ca. 16 m)",size=10,color=MID)
bf=P(0,0,52,21,"FFFFFF",ACC,1.25); 
hline(sl,X0,Y0,X0+52*S,Y0,ACC,1.25,True)
P(11,1.5,30,18,"3A444A","1E2226",1.0); lab(sl,X0+11*S,Y0+1.5*S,30*S,18*S,["Baukörper 30 × 18 m","Gastro EG · Wohnen OG","540 m²"],size=13,color=WHITE)
P(5,5,6,11,"CFE5EC","5B8EA3",1.0); lab(sl,X0+5*S,Y0+5*S,6*S,11*S,["Winter-","bereich"],size=9)
P(41.5,1.5,9.5,18,"E1E5E7"); lab(sl,X0+41.5*S,Y0+1.5*S,9.5*S,18*S,["ca. 8","Stell-","plätze","(Vorschlag)"],size=9)
P(0,3,4,15,"E8EBE6"); lab(sl,X0,Y0+3*S,4*S,15*S,["Grün"],size=9,color=MID)
tx(sl,X0+52*S+0.05,Y0+8*S,0.8,0.5,["Kirch-","straße","(Ost)"],size=9,color=MID,space=0)
# Nordpfeil + Maßstab
hline(sl,12.3,2.2,12.3,1.8,DK,1.5); tx(sl,12.2,1.45,0.3,0.3,"N",size=14,bold=True)
hline(sl,X0,6.15,X0+10*S,6.15,DK,2); tx(sl,X0,6.2,1.2,0.25,"10 m",size=9,color=GREY)
# Kennzahlen
for i,(a,b) in enumerate([("540 m²","Grundfläche Baukörper (30 × 18 m)"),("ca. 0,56","GRZ bei ca. 960 m² Grundstück (ANNAHME), zulässig 0,6"),("ca. 8","Stellplätze auf dem Grundstück, Rest über die öffentliche Parkfläche (Vorschlag)")]):
    kpi(sl,9.7,2.3+i*1.3,2.95,a,b,GREEN)
# 3 Lage im B-Plan
sl=page_b("Lageplan","Lage im Bebauungsplan: Entwurf der 1. Änderung, Stand 25.09.2026","Quelle: Stadt Werlte, B-Plan Nr. 123 „Ehemalige Grundschule“, 1. Änderung (Entwurf, noch nicht rechtskräftig). Der Stadtrat entscheidet im Dezember.")
img(sl,"/home/user/bau-projekt/praesentation/werlte_master/quellen_stadt/amtliche_unterlagen_sgwerlte/Ausschnitt_BP123_1Aend_Entwurf.png",0.7,1.95,6.2,4.6)
table(sl,7.2,1.95,5.43,[["Festsetzung (Entwurf)","Wert"],["Mischgebiet MI","GRZ 0,6"],["Vollgeschosse","II (zwingend)"],["Traufhöhe TH","6,50 m"],["Gebäudehöhe H","12,00 m"],["Sockelhöhe SH","0,30 m"],["Bauweise","offen"],["Dach","Hauptdach ≥ 38°, Wintergärten bis 70 m² ausgenommen"]],[2.6,2.83],size=12,rh=0.5,align=["l","l"])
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
tx(sl,8.6,2.2,4.0,3.5,[{"t":"1. OG","bold":True,"size":14,"color":ACC},"5 Wohnungen","Summe Wohnfläche ca. 415 m²","Zwei Vollgeschosse (EG, OG) = Traufhöhe 6,50 m"],size=12,space=6)
# 6 Staffel
sl=page_b("Grundriss","Staffelgeschoss in Holz: drei große Wohnungen mit Dachterrasse","Schematisch, Norden oben. Rücksprung 0,8 m, Maße ANNAHME. Das Staffelgeschoss ist ein drittes Geschoss und im Entwurf der 1. Änderung (II zwingend, TH 6,50 m) mit der Stadt abzustimmen.")
box(sl,X0,Y0,30*SC,18*SC,"EEF0F1","1E2226",1.0)
box(sl,X0+0.8*SC,Y0+0.8*SC,28.4*SC,16.4*SC,"FFFFFF","6B7378")
box(sl,X0+0.8*SC,Y0+0.8*SC,4.4*SC,16.4*SC,"9CA5AA","FFFFFF"); lab(sl,X0+0.8*SC,Y0+0.8*SC,4.4*SC,16.4*SC,["Treppe","Aufzug"],size=11)
w=(28.4-4.4)/3
for i in range(3):
    x=0.8+4.4+i*w; box(sl,X0+x*SC,Y0+0.8*SC,w*SC,16.4*SC,["E1E5E7","D6DADC","E1E5E7"][i],"FFFFFF"); lab(sl,X0+x*SC,Y0+0.8*SC,w*SC,16.4*SC,[f"Wohnung {i+6}","ca. 103 m²","3–4 Zimmer"],size=13)
tx(sl,X0,Y0+18*SC+0.1,9.2,0.5,"Dachterrasse umlaufend (äußerer Streifen, ca. 72 m²), Holzbauweise mit Klinker im Sockel.",size=11,color=GREY)
tx(sl,8.6,2.2,4.0,3.5,[{"t":"Staffelgeschoss","bold":True,"size":14,"color":ACC},"3 Wohnungen","Summe ca. 310 m²","Gesamthöhe ca. 9,90 m (ANNAHME), Entwurf: H 12,00 m"],size=12,space=6)
# 7 Ansicht Nord
sl=page_b("Ansichten","Ansicht Nord (Platzseite): verglaste Gastro, Klinker, Holz-Staffel","Schematisch, nicht maßstäblich genau. Höhenlinien aus dem Entwurf der 1. Änderung (Traufhöhe 6,50 m, Gebäudehöhe 12,00 m). Dachform und Höhen mit der Stadt abzustimmen.")
s=0.3; XA=0.9; G=6.3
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
for yy,t in [(6.5,"TH 6,50 m (Entwurf)"),(12.0,"H 12,00 m (Entwurf)")]:
    hline(sl,XA-0.4,G-yy*s,XA+30*s+0.4,G-yy*s,ACC,1.0,True); tx(sl,XA+30*s+0.5,G-yy*s-0.1,1.8,0.25,t,size=9,color=ACC)
tx(sl,XA+30*s+0.5,G-9.9*s-0.1,1.8,0.25,"ca. 9,90 m",size=9,color=GREY)
tx(sl,XA,G+0.1,9,0.3,"Erdgeschoss 3,50 m, Obergeschoss 3,00 m, Staffelgeschoss 3,40 m · Flachdach · ANNAHME",size=10,color=GREY)
# 8 Ansicht West
sl=page_b("Ansichten","Ansicht West: Wohneingang am Treppenhaus, Winterbereich davor","Schematisch, nicht maßstäblich genau. Höhenlinien aus dem Entwurf der 1. Änderung. Maße ANNAHME.")
XA=1.2
E(0,0,18,3.5,"CFE5EC","1E2226",0.75); E(0,3.5,18,3.0,"7B4A3F","1E2226")
for k in range(6): E(1+k*2.9,4.3,1.4,1.7,"CFE5EC","1E2226")
E(0.8,6.5,16.4,3.4,"B58B5A","1E2226")
for k in range(5): E(2+k*3.0,7.3,1.9,1.8,"CFE5EC","1E2226")
E(-0.3,9.9,18.6,0.25,"3A444A")
E(1,0,2.6,2.4,"1E2226"); 
E(5.5,0,11,3.0,"E8F2F5","5B8EA3",1.0); E(5.3,3.0,11.4,0.2,"3A444A")
hline(sl,XA-0.4,G,XA+18*s+0.4,G,DK,1.5)
for yy,t in [(6.5,"TH 6,50 m (Entwurf)"),(12.0,"H 12,00 m (Entwurf)")]:
    hline(sl,XA-0.4,G-yy*s,XA+18*s+0.4,G-yy*s,ACC,1.0,True); tx(sl,XA+18*s+0.5,G-yy*s-0.1,1.8,0.25,t,size=9,color=ACC)
tx(sl,XA+0.2,G+0.1,3.5,0.3,"Eingang Wohnen",size=10,color=GREY); tx(sl,XA+5.5*s,G+0.1,3.5,0.3,"Winterbereich ca. 6 × 11 m",size=10,color=GREY)
tx(sl,9.0,2.3,3.6,3.0,[{"t":"Zugänge","bold":True,"size":14,"color":ACC},"Wohnen: eigener Eingang am Westende mit Treppenhaus und Aufzug, getrennt von der Gastro.","Gastro: Eingang auf der Platzseite im Norden."],size=12,space=6)
# 9,10 Visualisierungen
sl=page_b("Visualisierung","So könnte das Haus am Marktplatz aussehen",VIS+" Das Bild zeigt ein Flachdach.")
img(sl,IM+"eingang_abend.jpg",0.7,1.95,11.93,4.55)
sl=page_b("Visualisierung","Außenbereich und Winterbereich bei Tag",VIS)
img(sl,IM+"terrasse_tag.jpg",0.7,1.95,5.9,4.45); img(sl,IM+"ecke_aussen.jpg",6.73,1.95,5.9,4.45)
# 11 Abstimmung
sl=page_b("Abstimmungsbedarf","Wo das Vorhaben vom Entwurf der 1. Änderung abweicht und was wir mit der Stadt klären möchten","Keine Aussage zur Zulässigkeit. Grundlage: BP 123 (rechtskräftig seit 14.04.2023) und Entwurf der 1. Änderung (Stand 25.09.2026, Ratsbeschluss im Dezember).")
table(sl,0.7,1.95,11.93,[["Punkt","Entwurf 1. Änderung","Vorhaben (Skizze)","Frage an die Stadt"],["Geschosse","II zwingend","EG, OG und Staffelgeschoss","Staffelgeschoss als drittes Geschoss möglich?"],["Höhen","TH 6,50 m, H 12,00 m","Hauptkörper 6,50 m, gesamt ca. 9,90 m","Staffel über der Traufe im Rahmen von H 12 m?"],["Dachform","Hauptdach ≥ 38°","Flachdach","Befreiung für Flachdach mit Staffel?"],["Winterbereich","Wintergärten bis 70 m² ausgenommen","ca. 66 m², verglast","Passt der Winterbereich in dieser Größe?"],["Baufenster","ca. 52 × 21 m (abgegriffen)","Baukörper 30 × 18 m","Maße und Zuordnung Baufeld 3 bestätigen"],["Stellplätze","P nördlich angrenzend","ca. 8 auf dem Grundstück","Mitnutzung der öffentlichen Parkfläche?"],["Fassade","Klinker, Holz/Metall bis 1/2","Klinker, Holz-Staffel, Glas im EG","Anteil Glas im EG zulässig?"]],[1.8,3.0,3.4,3.73],size=11,rh=0.55,align=["l","l","l","l"])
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
