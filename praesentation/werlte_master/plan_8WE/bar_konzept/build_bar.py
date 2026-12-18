import sys
sys.path.insert(0,"/home/user/bau-projekt/praesentation/werlte_master/plan_8WE/deck")
from ui import *
OUT="/home/user/bau-projekt/praesentation/werlte_master/plan_8WE/bar_konzept/Bar-Restaurant_Konzept_Anlage-Interessenbekundung_Baufeld3.pptx"
IM="/home/user/bau-projekt/praesentation/werlte_master/plan_8WE/bar_konzept/bilder/"
FOOT="Bar-Restaurant am Marktplatz · Anlage zur Interessenbekundung Neue Mitte Werlte, Baufeld 3 · Stand Dezember 2026"
d=Deck()
def page_b(section,title,source=None):
    sl=d.blank("FFFFFF")
    rect(sl,0,0,13.333,0.12,INK)
    tx(sl,0.7,0.42,9,0.3,section.upper(),size=11,color=GOLD,bold=True)
    tx(sl,0.7,0.72,11.9,1.1,title,size=26,color=INK,font=HF,line=0.95)
    ln=sl.shapes.add_connector(1,Inches(0.7),Inches(7.0),Inches(12.63),Inches(7.0)); ln.line.color.rgb=C(LINE); ln.line.width=Pt(0.5)
    tx(sl,0.7,7.1,10.5,0.25,FOOT,size=9,color=GREY); tx(sl,11.6,7.1,1.03,0.25,str(d.n),size=9,color=GREY,align=PP_ALIGN.RIGHT)
    if source: tx(sl,0.7,6.68,11.9,0.25,source,size=9,color=GREY)
    return sl
VIS="Visualisierungen (KI-gestützt) zur Orientierung, Gestaltung und Details folgen mit der Planung."
# 1 Titel
sl=d.blank("FFFFFF"); img(sl,IM+"eingang_abend.jpg",5.3,0,8.033,7.5); rect(sl,0,0,5.3,7.5,INK)
tx(sl,0.7,0.9,4.3,0.3,"NEUE MITTE WERLTE · BAUFELD 3",size=11,color=GOLD,bold=True)
tx(sl,0.7,1.9,4.4,2.4,"Bar-Restaurant am Marktplatz",size=34,color=WHITE,font=HF,line=0.95)
tx(sl,0.7,3.9,4.2,0.9,"Nutzungskonzept der Gastronomie im Erdgeschoss",size=16,color="D8D8D2")
tx(sl,0.7,5.0,4.2,0.9,"Anlage zur Interessenbekundung für den Erwerb eines Grundstücks zum Bau eines Wohn- und Geschäftshauses",size=11,color="B8B8B2")
tx(sl,0.7,6.2,4.3,0.9,["Interessent: Baschar, Jaber","Partner: Baschar, Bessam / Baschar, Daniel","Stand Dezember 2026"],size=10,color="B8B8B2",space=2)
# 2 Idee
sl=page_b("Das Vorhaben","Ein Bar-Restaurant für den ganzen Tag am neuen Marktplatz")
cols=[("Tagsüber","Frühstück, Mittagstisch und Kaffee am Marktplatz. Regional, frisch und schnell für Beschäftigte aus Rathaus und Umgebung."),("Abends","Restaurant mit moderner, regionaler Küche. Gemütlich, mit Bankettbänken, Kerzenlicht und offener Bar."),("Bar und Feiern","Cocktails, Wein und Bier an der Theke. Séparée mit 20 Plätzen für Geburtstage, Firmen- und Vereinsfeiern.")]
for i,(a,b) in enumerate(cols):
    x=0.7+i*4.1; rect(sl,x,1.95,3.8,0.06,GOLD); tx(sl,x,2.15,3.7,0.4,a,size=18,color=GREEN,font=HF); tx(sl,x,2.7,3.7,1.6,b,size=14)
kpi(sl,0.7,4.6,2.8,"ca. 420 m²","Nutzfläche Gastro netto (461 m² brutto)"); kpi(sl,3.7,4.6,2.8,"ca. 150","Plätze innen (130 Gastraum, 20 Séparée)",TERRA); kpi(sl,6.9,4.6,2.8,"bis 40","Plätze im Winterbereich und auf der Terrasse",GREEN); kpi(sl,9.9,4.6,2.7,"10","Barhocker an der Theke",GREY)
tx(sl,0.7,6.0,11.9,0.5,"Arbeitstitel: Bar-Restaurant am Marktplatz. Ein Name und eine Marke sind noch offen.",size=12,color=GREY)
# 3 Zielgruppen
sl=page_b("Das Vorhaben","Für wen: Beschäftigte, Familien, Vereine und Besucher aus dem Hümmling","Lage: am neuen Marktplatz neben dem Rathaus, mit der neuen Mitte ab Ende 2028 fertig. Die Terrasse zum Platz und die verglaste Fassade machen die Gastro sichtbar.")
table(sl,0.7,1.95,11.93,[["Zielgruppe","Wann","Was sie suchen"],["Beschäftigte aus Rathaus und Umgebung","Mittag, Di–Fr","schnell, frisch, fair im Preis"],["Familien und Senioren","Brunch am Wochenende","Platz, Frühstück, Kaffee und Kuchen"],["Paare und Freunde","Abend","gemütlich essen und trinken am Marktplatz"],["Vereine, Firmen, Familienfeiern","nach Absprache","Séparée mit Menü und Getränkepaket"],["Radtouristen und Besucher aus dem Hümmling","Sommer, Wochenende","Terrasse, Kaffee, regionale Küche"]],[4.6,2.8,4.5],size=14,rh=0.62,align=["l","l","l"])
# 4 Tag
sl=page_b("Das Vorhaben","Ein Tag in der Gastro: vom Frühstück bis zur Bar")
table(sl,0.7,1.95,7.4,[["Zeit","Angebot","Stimmung"],["10:00–14:00 (Sa, So)","Frühstück und Brunch, Kaffee","hell, entspannt, Familien"],["11:30–14:30 (Di–Fr)","Mittagstisch, Tagesgericht, Suppe","schnell, Tische für zwei und vier"],["14:30–17:00","Kaffee, Kuchen, Eis, kleine Karte","ruhig, Terrasse im Sommer"],["17:00–22:00","Abendessen, Wein, Bier","Kerzenlicht, Bankettbänke, Bar"],["ab 21:00 (Fr, Sa bis 01:00)","Bar, Cocktails, Musik leise","Theke, Lounge"]],[2.4,2.8,2.4],size=12,rh=0.7,align=["l","l","l"])
img(sl,IM+"terrasse_tag.jpg",8.4,1.95,4.23,3.5); tx(sl,8.4,5.5,4.2,0.3,"Terrasse am Marktplatz tagsüber (Visualisierung)",size=10,color=GREY)
tx(sl,0.7,6.2,7.4,0.4,"Öffnungszeiten sind ein Vorschlag und werden mit dem Betreiber festgelegt.",size=11,color=GREY)
# 6 Raumkonzept
sl=page_b("Raumkonzept","Erdgeschoss: Gastraum, Lounge, Bar, Séparée und Winterbereich","Schematisch, kein Bauplan, Norden (Platzseite) oben. Flächen netto nach Wandabzug, alle Maße ANNAHME. Treppenhaus und Aufzug (Wohnen) sind von der Gastro getrennt.")
PX,PY,SC=0.7,1.95,0.255
def R(x0,y0,x1,y1): return (PX+(x0+10)*SC,PY+y0*SC,(x1-x0)*SC,(y1-y0)*SC)
def zone(x0,y0,x1,y1,col,lines_,fc=INK,size=15,line=WHITE):
    X,Y,W,H=R(x0,y0,x1,y1); rect(sl,X,Y,W,H,col,line); tx(sl,X,Y,W,H,lines_,size=size,color=fc,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,space=0)
zone(-10,0,-6,18,"E4EAD8",["Baumreihe","Gehweg"],size=11,line="E4EAD8")
zone(-6,3.5,0,14.5,"CFE3EA",["Winterbereich","ca. 6 × 11 m","netto ca. 63 m²","bis 40 Plätze"],size=13,line="5B8EA3")
zone(0,0,4.4,18,"BFC5C2",["Treppe","Aufzug","(Wohnen)"],size=11)
zone(4.4,0,22,15.9,"E7D9A8",["Gastraum","netto ca. 267 m²","ca. 80 Plätze"],size=20)
zone(22,0,30,4.4,"D9A79A",["Lounge","netto ca. 29 m²","14 Plätze"])
zone(22,4.4,30,8.1,"7A5A3A",["Bar","netto ca. 27 m²","10 Hocker"],fc=WHITE)
zone(22,8.1,30,12.35,"CDB28F",["Séparée","netto ca. 31 m²","20 Plätze"])
zone(22,12.35,30,18,"EFE6C8",["Küche, Lager","netto ca. 38 m²"],size=13)
zone(4.4,15.9,22,18,"EFE6C8",["WC · Garderobe · Lager · netto ca. 27 m²"],size=12)
tx(sl,PX,PY-0.32,4.0,0.3,"Marktstraße (West)",size=11,color=GREY)
# 6b Flächen
sl=page_b("Raumkonzept","Flächen und Plätze: brutto im Achsmaß, netto nach Wandabzug","ANNAHME: 30 × 18 m, Außenwand 0,45 m, Innenwände 0,15 m, Wand zum Treppenhaus 0,30 m. Genaue Werte liefert der Architekt.")
table(sl,0.7,1.95,11.93,[["Zone","Brutto (Achsmaß)","Netto nach Wandabzug","Plätze"],["Gastraum mit Tischen","279,8 m²","267,1 m²","ca. 80 + 24 (Fenster- und Stehtische)"],["Lounge in der Ecke","35,2 m²","29,0 m²","14"],["Bar und Backbar","29,6 m²","26,5 m²","10 Hocker"],["Séparée","34,0 m²","30,6 m²","20"],["Küche und Lager","45,2 m²","38,3 m²","–"],["WC, Garderobe, Lager","37,0 m²","27,4 m²","–"],["Summe Gastro innen","460,8 m²","419,0 m² (Wandabzug 9 %)","ca. 150"],["Treppenhaus und Aufzug (Wohnen, nicht Gastro)","79,2 m²","–","–"],["Winterbereich (Wintergarten, außen)","66 m²","ca. 63 m²","bis 40"]],[4.6,2.2,2.7,2.43],size=13,rh=0.44,total=(7,))
tx(sl,0.7,6.4,11.9,0.25,"Gesamt je Geschoss: 460,8 m² Gastro + 79,2 m² Treppenhaus = 540 m² (30 × 18 m). Küche und Lager gelten als knapp für 150 Plätze und sind vom Gastro-Fachplaner zu prüfen.",size=10,color=GREY)
# 7 Gestaltung
sl=page_b("Gestaltung","Warm, dunkel, hochwertig: Olivgrün, Cognac, Eiche und Messing")
mats=[("Olivgrün","Wände mit Vertäfelung"),("Cognac","Samtbänke"),("Bordeaux","Kissen, Akzentlampe"),("Eiche","Tische, Theke oben"),("Anthrazit","Theke, geriffelte Front"),("Messing","Lampen, Details"),("Creme","Pampas, Textilien"),("Schwarzstahl","Glaswand mit Raster")]
for i,(a,b) in enumerate(mats):
    x=0.7+(i%2)*3.1; y=1.95+(i//2)*0.8; tx(sl,x,y,2.9,0.3,a,size=15,color=GREEN,font=HF); tx(sl,x,y+0.32,2.9,0.4,b,size=11,color=GREY)
tx(sl,0.7,5.25,6.1,1.4,["Licht: indirekte Voutenbeleuchtung an der Decke, Glaspendel mit Messing, Tischlichter mit Kerze.","Boden und Akustik: Betonoptik oder Mikrozement, Akustikdecke und Textilien gegen Lärm.","Details: Bogen-Spiegel, Pampasgras, Stahl-Glas-Trennwand zum Séparée."],size=11,color=INK,space=3)
img(sl,IM+"theke.jpg",7.1,1.95,5.53,4.0); tx(sl,7.1,6.0,5.5,0.25,"Theke mit geriffelter Front und Backbar (Visualisierung)",size=9,color=GREY)
# 8 Bilder innen
sl=page_b("Gestaltung","So kann es aussehen: Lounge und Séparée",VIS)
img(sl,IM+"lounge.jpg",0.7,1.95,5.9,3.6); img(sl,IM+"separee_gedeckt.jpg",6.75,1.95,5.88,3.6)
tx(sl,0.7,5.65,5.9,0.6,"Lounge in der Ecke am Fenster zum Platz, Bankettbänke aus Samt",size=12,color=GREY); tx(sl,6.75,5.65,5.9,0.6,"Séparée für Feiern mit 20 Plätzen, gedeckte Tafel",size=12,color=GREY)
# 9 Terrasse
sl=page_b("Gestaltung","Winterbereich und Terrasse: die Gastro belebt den Platz",VIS)
img(sl,IM+"terrasse_tag.jpg",0.7,1.95,6.0,3.4); img(sl,IM+"terrasse_abend.jpg",6.85,1.95,5.78,3.4)
tx(sl,0.7,5.5,11.9,1.1,[{"t":"Winterbereich: verglaster Wintergarten von ca. 6 × 11 m (ca. 66 m²) im 10-m-Streifen zur Marktstraße (Annahme), bis 40 Plätze, im Sommer zu öffnen; Heizstrahler und Windschutz verlängern die Saison."},{"t":"Die verglaste Fassade zeigt das Leben im Haus und zieht Gäste an. Die Wohnungen darüber haben eigene Eingänge und Balkone zur anderen Seite."}],size=13,space=6)
# 9b Theke gross
sl=page_b("Gestaltung","Die Bar: Theke mit zehn Hockern und beleuchteter Backbar",VIS)
img(sl,IM+"theke.jpg",0.7,1.95,11.93,4.55)
# 9c Haus am Platz
sl=page_b("Gestaltung","Das Haus am Marktplatz: Gastro im Erdgeschoss, Wohnen darüber",VIS+" Dachform und Gebäudemaße sind Teil der Planung und der Abstimmung mit der Stadt.")
img(sl,IM+"eingang_abend.jpg",0.7,1.95,7.4,4.55); img(sl,IM+"ecke_aussen.jpg",8.25,1.95,4.38,2.2); img(sl,IM+"terrasse_tag.jpg",8.25,4.3,4.38,2.2)
# 10 Einbettung
sl=page_b("Betrieb im Haus","Gastro unter Wohnungen: so sorgen wir für Ruhe und Ordnung","Alle Punkte werden in der Planung mit Fachplanern und mit der Stadt abgestimmt (NOCH OFFEN).")
cards=[("Eigene Zugänge","Treppenhaus und Aufzug zu den Wohnungen liegen am Westende, getrennt von der Gastro."),("Schallschutz","Schalldämmte Decke, leise Technik, Musik nur leise, Nutzungszeiten der Terrasse mit der Stadt klären."),("Küchenabluft","Abluft der Küche über Dach, weg von den Wohnungen."),("Stellplätze","Bedarf nach der Satzung der Stadt. Vorschlag: wasserdurchlässiger Belag, Mitnutzung der öffentlichen Parkfläche oder Ablöse.")]
for i,(a,b) in enumerate(cards):
    x=0.7+(i%2)*6.1; y=1.95+(i//2)*2.2; rect(sl,x,y,5.8,1.95,"F4F4F1",); tx(sl,x+0.3,y+0.2,5.2,0.4,a,size=16,color=GREEN,font=HF); tx(sl,x+0.3,y+0.75,5.2,1.1,b,size=13)
# 11 Beteiligte
sl=page_b("Betrieb im Haus","Beteiligte und Betrieb","Rollen und Stand laut heutigem Planungsstand; offene Punkte sind als solche gekennzeichnet.")
table(sl,0.7,1.95,11.93,[["Rolle","Wer","Stand"],["Interessent","Baschar, Jaber","Antragsteller"],["Partner","Baschar, Bessam / Baschar, Daniel","laut Formular"],["Betrieb der Gastro","Eigenbetrieb der Familie oder erfahrener Pächter","noch offen"],["Küche und Service","Küchenchef, Koch, Küchenhilfe, Service und Bar (ca. 5 Teilzeitkräfte)","Aufbau vor Eröffnung, Probebetrieb"],["Planung","Architekt, Energieberater, Gastro-Fachplaner","noch zu beauftragen"],["Bau","Bauunternehmen (Massivbau) und Zimmerei (Holz-Staffelgeschoss) aus dem Bekanntenkreis","vorgesehen"],["Betriebserfahrung","Die Familie führt bereits ein Restaurant","Angaben noch zu ergänzen"]],[2.3,6.2,3.4],size=12,rh=0.55,align=["l","l","l"])
# 12 Schritte
sl=page_b("Ausblick","Nächste Schritte bis zur Eröffnung Ende 2028")
st=[("Jetzt","Name, Marke und Zielgruppe festlegen, Betreiber oder Küchenchef ansprechen"),("Q4 2026","Gastro-Fachplaner: Küche, Lüftung, Schallschutz, genaue Plätze"),("Q1 2027","Angebote für den Ausbau einholen, Vorauswahl durch den Stadtrat im Januar 2027"),("2027","Innenarchitektur und Möbel, Speisekarte entwickeln"),("Mitte 2028","Personal einstellen, Probebetrieb, Genehmigungen"),("Ende 2028","Eröffnung zusammen mit der neuen Mitte")]
for i,(a,b_) in enumerate(st):
    y=1.95+i*0.78; rect(sl,0.7,y,0.5,0.5,TERRA if i==5 else GREEN,shape=MSO_SHAPE.OVAL); tx(sl,0.7,y,0.5,0.5,str(i+1),size=15,color=WHITE,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,font=HF); tx(sl,1.5,y+0.07,2.4,0.4,a,size=17,color=GREEN,font=HF,bold=True); tx(sl,4.0,y+0.09,8.5,0.4,b_,size=15)
d.prs.save(OUT); print("slides",d.n)
import zipfile,re,shutil
MAP={"3A3530":"1E2226","C08A5B":"1F5F6B","6E7B5E":"1F5F6B","B5654A":"4A5359","7A726A":"6B7378","EBE1D3":"EEF0F1","D8CCBC":"CBD0D3","F6F1E9":"FFFFFF","E7D9A8":"E1E5E7","D9A79A":"C5D1D6","CDB28F":"B2C0C7","7A5A3A":"3A444A","EFE6C8":"D6DADC","BFC5C2":"9CA5AA","CFE3EA":"CFE5EC","E4EAD8":"E8EBE6","F4F4F1":"F3F4F5"}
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
