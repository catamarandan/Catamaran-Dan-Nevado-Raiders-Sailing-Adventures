"""Lesson-specific, bilingual teaching figures for Section 16.

Every figure presents a concrete comparison, data example, or labeled model.
These are original vector diagrams; hypothetical records are labeled as such.
"""
import html
import textwrap

BG='#082735'; INK='#e5f3f5'; TEAL='#66ded2'; GOLD='#ffdc7b'; MUTED='#a6c1c9'; RED='#ff9f91'; BLUE='#7dafff'; GRID='#315361'
class Figure:
    def __init__(self,n,en,es):
        self.n=n
        self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 420" role="img" data-lesson-visual="true" data-visual-version="2"><title>{html.escape(en+" / "+es)}</title><rect width="380" height="420" rx="12" fill="{BG}"/>']
        self.text(20,27,en,17,TEAL);self.text(20,49,es,14,MUTED)
        self.line(20,61,360,61,GRID)
    def text(self,x,y,s,size=14,color=INK,anchor='start',italic=False):
        self.a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-family="Arial,sans-serif"'+(' font-style="italic"' if italic else '')+'>'+html.escape(str(s))+'</text>')
    def wrap(self,x,y,s,width=38,size=14,color=INK):
        for line in textwrap.wrap(s,width=width):self.text(x,y,line,size,color);y+=18
        return y
    def line(self,x1,y1,x2,y2,color=TEAL,w=2,dash=False):
        self.a.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"'+(' stroke-dasharray="5 4"' if dash else '')+'/>')
    def rect(self,x,y,w,h,color=GRID,stroke=None,rx=5):
        self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}"'+(f' stroke="{stroke}"' if stroke else '')+'/>')
    def circle(self,x,y,r,color=TEAL,stroke=None):
        self.a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"'+(f' stroke="{stroke}"' if stroke else '')+'/>')
    def path(self,d,color='none',stroke=TEAL,w=2):
        self.a.append(f'<path d="{d}" fill="{color}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    def footer(self,en,es):
        self.line(20,342,360,342,GRID)
        y=self.wrap(20,364,en,43,14,GOLD)
        self.wrap(20,y+3,es,46,13,MUTED)
    def fish(self,x,y,w=120,h=44,color=TEAL):
        self.a.append(f'<g transform="translate({x} {y}) scale({w/120} {h/44})">')
        self.path('M0 22 Q35 -10 91 12 L120 0 L120 44 L91 32 Q35 54 0 22 Z',color,color)
        self.circle(18,19,3,BG)
        self.path('M39 8 L58 -9 L72 8',color,color)
        self.line(30,10,34,33,BG,1.5)
        self.a.append('</g>')
    def table(self,headers,rows,widths=None,y=92):
        xs=[20,190] if widths is None else widths
        for x,h in zip(xs,headers):self.text(x,y,h,13,TEAL)
        self.line(20,y+9,360,y+9,GRID)
        for row in rows:
            y+=38
            for x,s in zip(xs,row):self.text(x,y,s,14)
            self.line(20,y+11,360,y+11,GRID,1)
    def bars(self,rows,maximum=100,y=116,unit='%'):
        # Separate label rows from bars; axis begins at zero.
        for en,es,value,color in rows:
            self.text(20,y,en+' / '+es,13)
            self.rect(20,y+10,290,21,GRID,rx=0)
            self.rect(20,y+10,290*value/maximum,21,color,rx=0)
            self.text(320,y+26,f'{value}{unit}',14,color)
            y+=65
    def finish(self,caption):
        return {'svg':''.join(self.a)+'</svg>','caption':caption,'source_blob':None}

def build_panels():
    out={}
    def save(f,en,es):out[f's16-l{f.n:02}.html']=f.finish([en,es])

    f=Figure(1,'Observe before naming','Observar antes de nombrar')
    f.fish(60,150,235,86)
    f.line(173,140,206,93);f.text(190,85,'Dorsal fin / Aleta dorsal',13,TEAL,anchor='middle')
    f.line(291,181,335,133);f.text(270,117,'Tail / Cola',14,TEAL)
    f.line(95,187,68,263);f.text(20,286,'Visible eye / Ojo visible',14,TEAL)
    f.footer('Visible anatomy ≠ a species diagnosis.','Anatomía visible ≠ diagnóstico de especie.')
    save(f,'Schematic fish: label observed features before proposing a species. A species identification needs diagnostic evidence.','Pez esquemático: describe rasgos observados antes de proponer especie. Identificarla requiere pruebas diagnósticas.')

    f=Figure(2,'Read a scientific name','Leer un nombre científico')
    f.text(33,120,'Acropora',28,TEAL,italic=True);f.text(200,120,'palmata',28,GOLD,italic=True)
    f.line(36,135,153,135);f.line(202,135,312,135,GOLD)
    f.text(38,163,'Genus / Género',14,TEAL);f.text(200,163,'Specific epithet',14,GOLD);f.text(200,183,'Epíteto específico',13,GOLD)
    f.text(20,226,'Capital A / A mayúscula',14);f.text(20,250,'Lowercase p / p minúscula',14)
    f.text(20,292,'Acropora cervicornis',23,TEAL,italic=True)
    f.footer('Same genus; a different species name.','Mismo género; otro nombre de especie.')
    save(f,'The two-part names share a genus but have different specific epithets. Italics distinguish scientific names.','Los nombres binominales comparten género, pero difieren en epíteto específico. La cursiva distingue nombres científicos.')

    f=Figure(3,'From kingdom to species','Del reino a la especie')
    ranks=[('Kingdom / Reino','Animalia'),('Phylum / Filo','Cnidaria'),('Class / Clase','Anthozoa'),('Order / Orden','Scleractinia'),('Family / Familia','Acroporidae'),('Genus / Género','Acropora'),('Species / Especie','A. palmata')]
    for i,(rank,name) in enumerate(ranks):
        y=93+i*34;f.line(26,y-7,38+i*3,y-7,GRID);f.text(44,y,rank,13,MUTED);f.text(202,y,name,16,TEAL if i<5 else GOLD,italic=i>=5)
    f.line(26,86,26,290,GRID)
    f.footer('Elkhorn coral: nested named groups.','Coral cuerno de alce: grupos anidados.')
    save(f,'Selected ranks for Acropora palmata, following NOAA’s species classification; intermediate ranks are omitted.','Rangos seleccionados de Acropora palmata según la clasificación de NOAA; se omiten rangos intermedios.')

    f=Figure(4,'Follow a two-choice key','Seguir una clave de dos opciones')
    f.text(190,91,'Shell visible? / ¿Concha visible?',15,TEAL,anchor='middle')
    f.line(190,103,94,145);f.line(190,103,293,145)
    f.text(50,147,'Yes / Sí',14);f.text(270,147,'No',14)
    f.line(94,154,80,172);f.line(293,154,296,232)
    f.text(80,188,'Openings / Aberturas',13,anchor='middle');f.line(80,198,53,232);f.line(80,198,146,232)
    f.circle(52,263,24,GOLD);f.circle(52,263,6,BG);f.text(52,309,'A: 1',15,anchor='middle')
    f.circle(151,263,24,GOLD);f.circle(143,263,5,BG);f.circle(160,263,5,BG);f.text(151,309,'B: 2',15,anchor='middle')
    f.rect(267,239,58,44,TEAL);f.text(296,309,'C',15,anchor='middle')
    f.footer('Hidden feature? Stop; do not guess.','¿Rasgo oculto? Detente; no adivines.')
    save(f,'A teaching key for three invented drawings, not a key to real marine species. Follow only observable characters.','Clave didáctica para tres dibujos inventados, no para especies marinas reales. Sigue solo caracteres observables.')

    f=Figure(5,'Five labels, three taxa','Cinco etiquetas, tres taxones')
    f.text(25,90,'Original / Original',14,MUTED);f.text(226,90,'Accepted / Aceptado',14,TEAL)
    for i,s in enumerate(['A','A-old / A-antiguo','B','B-old / B-antiguo','C']):
        y=124+i*40;f.text(25,y,s,14);target=[145,145,225,225,305][i];f.line(165,y-5,220,target-5,GRID)
    for y,s in [(145,'A'),(225,'B'),(305,'C')]:f.circle(244,y-5,17,TEAL);f.text(244,y,s,17,BG,anchor='middle')
    f.footer('Richness after name review: 5 − 2 = 3.','Riqueza tras revisar nombres: 5 − 2 = 3.')
    save(f,'Hypothetical synonym reconciliation: A-old and B-old are redundant names, not additional species or extinctions.','Conciliación hipotética: A-antiguo y B-antiguo son nombres redundantes, no especies adicionales ni extinciones.')

    f=Figure(6,'One association, two partners','Una asociación, dos socios')
    f.path('M85 291 L85 185 Q76 156 105 148 Q135 156 126 185 L126 291 Z','#375c6a',TEAL)
    for x in [74,88,105,122,138]:f.path(f'M105 155 Q{x} 123 {x} 103','none',TEAL,5)
    for x,y in [(96,192),(115,213),(98,240),(113,266)]:f.circle(x,y,6,GOLD)
    f.line(129,188,191,155,GOLD);f.circle(243,141,37,'none',GOLD)
    for x,y in [(230,130),(251,148),(254,123)]:f.circle(x,y,8,GOLD)
    f.text(176,208,'Algal partners',16,GOLD);f.text(176,230,'Socios algales',15,GOLD)
    f.text(52,323,'Coral animal / Animal coralino',15,TEAL)
    f.footer('Close association does not mean one taxon.','Asociación estrecha no implica un taxón.')
    save(f,'Schematic coral polyp and algal partners. The magnified cells illustrate separate biological identities, not anatomical scale.','Pólipo coralino y socios algales esquemáticos. Las células ampliadas ilustran identidades separadas, sin escala anatómica.')

    f=Figure(7,'Image quality changes success','La calidad cambia los resultados')
    f.text(20,92,'Same 20 drawings / Mismos 20 dibujos',14)
    f.bars([('Clear','Nítidas',80,TEAL),('Blurred','Borrosas',40,BLUE)],y=129)
    f.text(20,273,'16/20 = 80% identified / identificados',14,TEAL)
    f.text(20,300,'8/20 = 40% identified / identificados',14,BLUE)
    f.footer('The collection did not lose species.','La colección no perdió especies.')
    save(f,'Hypothetical controlled comparison. Bars show identification success, not species abundance or habitat quality.','Comparación controlada hipotética. Barras de éxito de identificación, no abundancia ni calidad del hábitat.')

    f=Figure(8,'Measure the same endpoints','Medir los mismos extremos')
    f.fish(50,158,260,62)
    f.line(50,245,247,245,GOLD);f.line(50,236,50,254,GOLD);f.line(247,236,247,254,GOLD)
    f.text(148,272,'Standard length = 80 mm',14,GOLD,anchor='middle');f.text(148,291,'Longitud estándar',13,GOLD,anchor='middle')
    f.line(330,164,330,214,BLUE);f.line(322,164,338,164,BLUE);f.line(322,214,338,214,BLUE)
    f.line(143,164,317,164,BLUE,1,True);f.line(143,214,317,214,BLUE,1,True)
    f.text(329,134,'20 mm',14,BLUE,anchor='middle');f.text(20,106,'Depth / Altura corporal',14,BLUE)
    f.footer('Depth ÷ length = 20/80 = 0.25 = 25%.','Altura ÷ longitud = 20/80 = 0,25 = 25%.')
    save(f,'Hypothetical measurements on a schematic fish. Standard length excludes the tail fin; body depth excludes projecting fins. Diagram not to scale.','Mediciones hipotéticas en pez esquemático. Longitud estándar excluye aleta caudal y altura corporal excluye aletas salientes. Sin escala.')

    f=Figure(9,'A name lookup is not an ID','Buscar un nombre no identifica')
    f.rect(20,84,340,145,'#103c4b',GRID)
    f.text(35,113,'WoRMS record / Registro WoRMS',15,TEAL)
    f.text(35,148,'Mobula birostris',23,italic=True)
    f.text(35,180,'AphiaID: 1026118',17,GOLD);f.text(35,211,'Accepted / Aceptado',15)
    f.fish(35,262,108,39,BLUE);f.text(177,280,'Photo identity?',17);f.text(177,304,'¿Identidad en foto?',15)
    f.footer('Name match ≠ verified animal identity.','Coincidencia ≠ identidad verificada.')
    save(f,'A real WoRMS taxon identifier paired with an unrelated schematic observation: validating a name does not validate the organism.','Identificador real de WoRMS junto a una observación esquemática no relacionada: validar nombre no valida organismo.')

    f=Figure(10,'Images are not individuals','Las imágenes no son individuos')
    for i in range(10):
        x=20+(i%5)*69;y=90+(i//5)*76;f.rect(x,y,62,59,'#103c4b',GRID);f.fish(x+7,y+19,45,17);f.text(x+31,y+52,str(i+1),12,MUTED,anchor='middle')
    f.line(190,231,190,263,GOLD);f.rect(66,267,248,45,'#103c4b',GOLD);f.text(190,295,'Observation / Observación O17',15,GOLD,anchor='middle')
    f.footer('10 images of the same animal = 1 animal.','10 imágenes del mismo animal = 1 animal.')
    save(f,'Hypothetical image set with one verified individual. Link related images to one observation instead of counting each file as an animal.','Conjunto hipotético de un individuo verificado. Vincula imágenes a una observación; no cuentes cada archivo como animal.')

    f=Figure(11,'Two records, one taxon','Dos registros, un taxón')
    f.table(['Record / Registro','Date / Fecha'],[['O01','2026-01-01'],['O02','2026-01-02']])
    f.path('M60 125 H85 V232 H175');f.path('M60 163 H75 V240 H175');f.line(175,232,175,249)
    f.rect(28,249,324,69,'#103c4b',TEAL);f.text(190,276,'Mobula birostris',22,TEAL,anchor='middle',italic=True);f.text(190,303,'Taxon ID / ID taxonómico: 1026118',14,anchor='middle')
    f.footer('Occurrence IDs differ; taxon ID is shared.','ID de registros distintos; taxón compartido.')
    save(f,'Hypothetical dated occurrences use distinct record IDs while referring to one real WoRMS taxon record.','Presencias hipotéticas fechadas usan ID distintos, pero remiten al mismo registro taxonómico real de WoRMS.')

    f=Figure(12,'Count species and individuals','Contar especies e individuos')
    for i,(label,n,col) in enumerate([('A',4,TEAL),('B',3,BLUE),('C',3,GOLD)]):
        y=109+i*65;f.text(25,y+20,label,22,col)
        for j in range(n):f.fish(78+j*65,y+2,45,20,col)
    f.text(20,312,'N = 4 + 3 + 3 = 10; richness / riqueza = 3',14)
    f.footer('Species A: 4/10 × 100 = 40% of individuals.','Especie A: 40% de los individuos.')
    save(f,'Hypothetical sample: three identified species, ten individuals. Shapes represent individuals; colors mark species A, B, and C.','Muestra hipotética: tres especies identificadas, diez individuos. Formas = individuos; colores = especies A, B y C.')

    f=Figure(13,'Read records with survey effort','Leer registros con esfuerzo')
    cells=[('4','30 min'),('0','30 min'),('—','0 min'),('2','30 min'),('—','0 min'),('1','30 min')]
    for i,(count,effort) in enumerate(cells):
        x=20+(i%3)*114;y=90+(i//3)*99;f.rect(x,y,105,89,'#103c4b' if count!='—' else '#172a32',GRID)
        f.text(x+52,y+37,count,28,TEAL if count!='—' else MUTED,anchor='middle');f.text(x+52,y+69,effort,14,MUTED,anchor='middle')
    f.text(20,310,'Count / Conteo; survey time / tiempo',14)
    f.footer('Zero detected ≠ not surveyed (—).','Cero detectados ≠ sin muestreo (—).')
    save(f,'Hypothetical grid. A recorded zero follows a survey; a dash marks no survey. Even a surveyed zero does not establish true absence.','Cuadrícula hipotética. Cero sigue a un muestreo; raya indica sin muestreo. Un cero tampoco demuestra ausencia real.')

    f=Figure(14,'Compare names across years','Comparar nombres entre años')
    f.table(['Year / Año','Written names / Nombres'],[['1','X, Y'],['2','X']])
    f.rect(20,225,340,49,'#103c4b',GOLD);f.text(190,255,'Y = synonym / sinónimo de X',17,GOLD,anchor='middle')
    f.text(20,311,'Accepted taxa / Taxones aceptados: 1 → 1',15,TEAL)
    f.footer('Two labels becoming one ≠ extinction.','Dos etiquetas pasan a una ≠ extinción.')
    save(f,'Hypothetical time series reconciled with the same taxonomy: apparent loss of a label is not evidence of species loss.','Serie hipotética conciliada con igual taxonomía: perder una etiqueta no demuestra perder una especie.')

    f=Figure(15,'Size groups are not species','Grupos de tamaño no son especies')
    f.text(20,98,'One invented species / Una especie ficticia',14,TEAL)
    for i in range(5):f.fish(22+i*69,135,43,19,TEAL)
    for i in range(5):f.fish(20+i*69,221,60,27,TEAL)
    f.text(20,191,'5 small / pequeños',16);f.text(20,290,'5 large / grandes',16)
    f.footer('2 size groups; 10 individuals; 1 species.','2 tamaños; 10 individuos; 1 especie.')
    save(f,'Invented drawings demonstrate within-species size variation. Size categories alone do not delimit species.','Dibujos inventados muestran variación de tamaño dentro de especie. Las categorías de tamaño no delimitan especies.')

    f=Figure(16,'How far can each ID go?','¿Hasta qué rango llega cada ID?')
    f.text(20,93,'20 records / registros; one rank each',14)
    groups=[('Species / Especie',12,TEAL),('Genus only / Solo género',5,BLUE),('Family only / Solo familia',3,GOLD)]
    for i,(label,n,col) in enumerate(groups):
        y=122+i*62;f.text(20,y,label,14,col)
        for j in range(n):f.rect(20+j*22,y+12,16,19,col,rx=2)
        f.text(333,y+28,str(n),16,col)
    f.footer('Species resolution = 12/20 × 100 = 60%.','Resolución a especie = 12/20 × 100 = 60%.')
    save(f,'Hypothetical records counted once at the most specific supported rank. The broader identifications are not automatically wrong.','Registros hipotéticos contados una vez en el rango más preciso respaldado. Identificaciones amplias no son automáticamente erróneas.')

    f=Figure(17,'Rotate branches, keep relatives','Rotar ramas, conservar parentesco')
    for x,flip in [(25,False),(211,True)]:
        a,b=('A','B') if not flip else ('B','A')
        f.path(f'M{x} 212 H{x+22} M{x+22} 150 V270 M{x+22} 150 H{x+58} M{x+58} 120 V180 M{x+58} 120 H{x+110} M{x+58} 180 H{x+110} M{x+22} 270 H{x+110}')
        for y,s in [(125,a),(185,b),(275,'C')]:f.text(x+119,y,s,17,TEAL if s!='C' else MUTED)
        f.circle(x+58,150,4,GOLD)
    f.text(190,310,'Same topology / Misma topología',17,GOLD,anchor='middle')
    f.footer('A and B are sisters in both trees.','A y B son hermanos en ambos árboles.')
    save(f,'Two equivalent rooted trees for hypothetical taxa. Branch rotation preserves ancestry; neither diagram has a time scale.','Dos árboles enraizados equivalentes de taxones hipotéticos. Rotar ramas conserva ascendencia; ninguno tiene escala temporal.')

    f=Figure(18,'Compare aligned DNA positions','Comparar posiciones de ADN')
    f.text(20,93,'10 positions / posiciones',15,MUTED)
    for row,seq in enumerate(['ACGTACGTAC','ACGTTCGTAC']):
        y=126+row*62
        f.text(20,y+19,str(row+1),14,MUTED)
        for i,base in enumerate(seq):
            x=45+i*30;f.rect(x,y,26,31,RED if i==4 else '#103c4b',GRID,2);f.text(x+13,y+22,base,18,BG if i==4 else INK,anchor='middle')
    f.text(190,275,'1 difference / 1 diferencia',19,GOLD,anchor='middle')
    f.text(190,309,'1 ÷ 10 × 100 = 10%',23,GOLD,anchor='middle')
    f.footer('A difference is not a species threshold.','Una diferencia no es umbral de especie.')
    save(f,'Invented ten-base sequences illustrate uncorrected sequence difference. This short example cannot delimit real species.','Secuencias inventadas de diez bases ilustran diferencia no corregida. Este ejemplo breve no delimita especies reales.')

    f=Figure(19,'One ray, a revised genus','Una raya, un género revisado')
    f.path('M190 110 Q170 158 78 184 L149 199 L185 215 L190 290 L195 215 L231 199 L302 184 Q210 158 190 110 Z','#375c6a',TEAL,2)
    f.text(190,94,'Manta birostris',23,MUTED,anchor='middle',italic=True)
    f.text(190,320,'Mobula birostris',25,GOLD,anchor='middle',italic=True)
    f.footer('Historical → accepted combination.','Combinación histórica → aceptada.')
    save(f,'WoRMS accepts Mobula birostris, AphiaID 1026118. The ray silhouette is schematic and is not a species-identification guide.','WoRMS acepta Mobula birostris, AphiaID 1026118. La silueta es esquemática, no una guía de identificación específica.')

    f=Figure(20,'Does the guide fit the record?','¿La guía sirve para el registro?')
    f.wrap(20,91,'Example guide: adult reef fishes, Bay A',41,14,TEAL)
    f.wrap(20,130,'Guía ejemplo: peces adultos de arrecife, bahía A',44,13,MUTED)
    data=[('Adult reef fish / Pez adulto','A','yes'),('Larva / Larva','A','?'),('Adult reef fish / Pez adulto','B','?')]
    f.text(20,191,'Observation / Observación',13,TEAL);f.text(259,178,'Bay',12,TEAL);f.text(252,193,'Bahía',12,TEAL);f.text(316,178,'Fits?',12,TEAL);f.text(306,193,'¿Sirve?',12,TEAL)
    for i,(desc,bay,fit) in enumerate(data):
        y=224+i*42;f.line(20,y-22,360,y-22,GRID);f.text(20,y,desc,13);f.text(265,y,bay,16);f.text(312,y,'Yes/Sí' if fit=='yes' else '?',14,GOLD)
    f.footer('Check geography, group, and life stage.','Revisa región, grupo y etapa vital.')
    save(f,'Hypothetical guide-scope test: “Yes” marks a suitable scope, not a verified identification. Question marks require another reference.','Prueba hipotética de alcance: «Sí» indica alcance apropiado, no identificación verificada. Interrogantes requieren otra referencia.')

    f=Figure(21,'Compare coral branch forms','Comparar formas de ramas')
    # Broad flattened branches contrasted with slender cylindrical branches.
    f.path('M80 267 L74 212 L40 189 L33 157 L53 161 L74 183 L72 139 L53 111 L73 102 L93 133 L97 182 L118 164 L123 124 L144 127 L142 177 L104 212 L108 267 Z','#b99870',GOLD,2)
    f.path('M267 269 L263 204 L232 167 L222 118 M262 204 L290 170 L315 137 M263 204 L270 142 L294 108 M232 167 L212 155 M290 170 L313 183','none','#d8bd93',10)
    f.text(91,300,'A. palmata',19,GOLD,anchor='middle',italic=True);f.text(269,300,'A. cervicornis',19,GOLD,anchor='middle',italic=True)
    f.text(91,326,'Flattened / Aplanadas',12,anchor='middle');f.text(269,326,'Cylindrical / Cilíndricas',12,anchor='middle')
    f.footer('Growth form helps; it is not a full key.','La forma ayuda; no es una clave completa.')
    save(f,'Schematic branch-form comparison based on NOAA descriptions. Variation, damage, and viewing angle can prevent species-level identification.','Comparación esquemática según descripciones de NOAA. Variación, daño y ángulo pueden impedir identificar a especie.')

    f=Figure(22,'Species and zones differ','Especies y zonas son distintas')
    f.path('M20 105 Q80 70 124 115 T233 115 T360 98 L360 290 Q297 270 240 300 T126 294 T20 305 Z','#103c4b',GRID)
    for x,label in [(70,'A'),(190,'B'),(310,'C')]:
        f.fish(x-29,161,58,26);f.text(x,241,'Zone / Zona',12,MUTED,anchor='middle');f.text(x,266,label,20,GOLD,anchor='middle')
    f.line(130,108,130,297,GOLD,2,True);f.line(250,108,250,295,GOLD,2,True)
    f.footer('1 species across 3 management zones.','1 especie en 3 zonas de gestión.')
    save(f,'Hypothetical map: all fish symbols represent species A; dashed administrative boundaries do not establish biological population boundaries.','Mapa hipotético: los peces representan especie A; límites administrativos discontinuos no establecen límites poblacionales biológicos.')

    f=Figure(23,'Agreement is not accuracy','Concordancia no es exactitud')
    f.text(219,90,'Reviewer 2 / Revisor 2',14,TEAL,anchor='middle')
    f.text(188,120,'A',18);f.text(278,120,'B',18)
    f.text(20,153,'Reviewer 1',13,MUTED);f.text(20,172,'Revisor 1',13,MUTED)
    for i,row in enumerate([[9,1],[1,9]]):
        f.text(125,177+i*70,'AB'[i],18)
        for j,value in enumerate(row):
            f.rect(151+j*90,139+i*70,77,57,TEAL if i==j else '#58413e');f.text(190+j*90,176+i*70,str(value),27,BG if i==j else INK,anchor='middle')
    f.text(190,315,'(9 + 9) / 20 × 100 = 90%',23,GOLD,anchor='middle')
    f.footer('Both reviewers can share the same error.','Ambos pueden compartir el mismo error.')
    save(f,'Hypothetical two-label agreement table: diagonal cells are agreement; off-diagonal cells are disagreement. No true reference labels are supplied.','Tabla hipotética de concordancia: diagonal = acuerdo; fuera = desacuerdo. No se aportan etiquetas verdaderas de referencia.')

    f=Figure(24,'Coverage needs an overlap','La cobertura necesita intersección')
    f.text(20,91,'40 records / registros',15,TEAL)
    f.table(['With images / Con foto','Reviewed / Revisados'],[['30/40 = 75%','24/40 = 60%']],y=123)
    f.text(20,219,'Both / Ambas: minimum / mínimo',14,MUTED)
    f.text(190,249,'30 + 24 − 40 = 14',22,GOLD,anchor='middle')
    f.text(20,284,'Both / Ambas: maximum / máximo',14,MUTED)
    f.text(190,315,'min(30, 24) = 24',22,GOLD,anchor='middle')
    f.footer('Between 14 and 24 have both; not known exactly.','Entre 14 y 24 tienen ambas; total incierto.')
    save(f,'Worked bounds for the lesson’s hypothetical records. Separate coverage totals do not specify the exact overlap.','Límites calculados para los registros hipotéticos de la lección. Los totales separados no fijan la superposición exacta.')

    f=Figure(25,'A detection can drift','Una detección puede desplazarse')
    f.fish(29,123,112,41)
    for i in range(5):f.circle(148+i*37,172+i*17,4,GOLD)
    f.line(103,233,290,233,TEAL,3);f.path('M280 226 L292 233 L280 240','none',TEAL,3)
    f.text(190,269,'Current / Corriente',16,TEAL,anchor='middle')
    f.rect(310,183,30,98,'none',GOLD);f.line(310,207,340,207,GOLD)
    f.text(21,102,'Source / Origen',14);f.text(236,315,'Sample / Muestra',15,GOLD)
    f.footer('DNA location ≠ exact animal location.','Ubicación del ADN ≠ ubicación del animal.')
    save(f,'Conceptual transport diagram, not a prediction of distance or speed. eDNA interpretation also requires controls and reference checks.','Diagrama conceptual, no predicción de distancia ni velocidad. Interpretar ADN ambiental requiere controles y referencias.')

    f=Figure(26,'More species—or more searching?','¿Más especies o más búsqueda?')
    f.table(['Before / Antes','After / Después'],[['8 species / especies','12 species / especies'],['Short survey / Breve','Long survey / Largo'],['Old camera / Antigua','New camera / Nueva']],y=97)
    f.text(190,294,'Observed change / Cambio observado',14,MUTED,anchor='middle')
    f.text(190,324,'12 − 8 = +4',25,GOLD,anchor='middle')
    f.footer('Changed methods confound the comparison.','Cambiar métodos confunde la comparación.')
    save(f,'The hypothetical before–after counts are from unequal observation conditions; +4 recorded species does not isolate a project effect.','Conteos hipotéticos antes/después con condiciones distintas; +4 especies registradas no aísla el efecto del proyecto.')

    f=Figure(27,'Share a location at the right scale','Compartir con la escala adecuada')
    for x,title,sub in [(20,'Restricted','Restringido'),(207,'Public','Público')]:
        for i in range(4):
            for j in range(4):f.rect(x+i*36,126+j*36,34,34,'#103c4b',GRID,0)
        f.text(x+70,94,title,17,TEAL,anchor='middle');f.text(x+70,115,sub,13,MUTED,anchor='middle')
    f.circle(20+82,126+66,6,GOLD)
    f.rect(207+36,126+36,70,70,'#6e6747',GOLD,0)
    f.text(90,303,'Exact / Exacto',15,GOLD,anchor='middle');f.text(277,303,'Generalized',15,GOLD,anchor='middle');f.text(277,323,'Generalizado',14,GOLD,anchor='middle')
    f.footer('Keep precise data; share a broader area.','Conserva precisión; comparte área amplia.')
    save(f,'Hypothetical sensitive locality. Follow the relevant sharing guidance; never replace accurate private coordinates with invented ones.','Localidad sensible hipotética. Sigue pautas pertinentes; nunca sustituyas coordenadas privadas correctas por inventadas.')

    f=Figure(28,'Equal richness can hide change','Igual riqueza puede ocultar cambio')
    f.text(20,88,'Hypothetical counts / Conteos hipotéticos',14,MUTED)
    f.text(190,112,'Before → After',13,TEAL)
    f.table(['Species / Especie','Antes → Después'],[['A','10 → 2'],['B','10 → 18'],['C–F (each / cada una)','5 → 5']],widths=[20,190],y=126)
    f.text(190,301,'Richness / Riqueza: 6 → 6',21,GOLD,anchor='middle')
    f.footer('Abundance changed; richness stayed equal.','Cambió abundancia; riqueza permaneció igual.')
    save(f,'Invented six-species example: both samples have 40 individuals, but A declines and B increases. Richness alone misses composition changes.','Ejemplo inventado de seis especies: ambas muestras tienen 40 individuos, pero A disminuye y B aumenta. Riqueza sola omite cambios de composición.')

    f=Figure(29,'A clade includes every descendant','Un clado incluye todo descendiente')
    f.rect(112,88,225,143,'#164b48',TEAL)
    f.path('M28 252 H67 M67 157 V290 M67 157 H147 M147 120 V198 M147 120 H291 M147 198 H291 M67 290 H291')
    for y,s in [(125,'A'),(203,'B'),(295,'C')]:f.text(308,y,s,19,GOLD)
    f.circle(147,157,5,GOLD);f.text(221,254,'A + B',20,TEAL,anchor='middle')
    f.footer('A + B and their ancestor form this clade.','A + B y su ancestro forman este clado.')
    save(f,'Hypothetical rooted tree: the highlighted group contains the common ancestor of A and B and both descendants. Excluding B would break that grouping.','Árbol hipotético: el grupo resaltado incluye ancestro común de A y B y ambos descendientes. Excluir B rompería ese grupo.')

    f=Figure(30,'Type versus study specimen','Tipo frente a ejemplar de estudio')
    for x,tag,col in [(20,'TYPE / TIPO',GOLD),(202,'VOUCHER',TEAL)]:
        f.rect(x,91,158,205,'#103c4b',GRID);f.fish(x+22,124,111,43,col);f.rect(x+11,201,136,74,'#163240',col)
        f.text(x+79,223,tag,15,col,anchor='middle');f.text(x+79,249,'CAT-001' if x==20 else 'CAT-204',17,INK,anchor='middle')
    f.text(98,316,'Name anchor',14,GOLD,anchor='middle');f.text(281,316,'Study evidence',14,TEAL,anchor='middle')
    f.text(98,333,'Ancla del nombre',12,MUTED,anchor='middle');f.text(281,333,'Prueba del estudio',12,MUTED,anchor='middle')
    f.footer('A study voucher is not always a type.','Ejemplar de estudio no siempre es tipo.')
    save(f,'Fictional catalog cards contrast a name-bearing type with an ordinary voucher. Neither status depends on being the largest or most typical specimen.','Fichas ficticias comparan tipo portanombre y ejemplar de referencia ordinario. El estado no depende de ser el mayor ni el más típico.')

    f=Figure(31,'Compare classroom ID resolution','Comparar resolución entre aulas')
    f.table(['Team / Equipo','Species IDs / ID a especie'],[['Coast / Costa','12 of / de 20'],['Inland / Interior','6 of / de 10']],widths=[20,180],y=102)
    f.text(190,257,'12/20 = 6/10 = 60%',25,GOLD,anchor='middle')
    f.rect(20,284,204,22,TEAL,rx=0);f.rect(224,284,136,22,GRID,rx=0)
    f.footer('Equal resolution does not mean equal richness.','Igual resolución no implica igual riqueza.')
    save(f,'Hypothetical classroom exchange. Compare the supported identification rank and methods before interpreting ecological differences.','Intercambio escolar hipotético. Compara rango respaldado y métodos antes de interpretar diferencias ecológicas.')

    f=Figure(32,'Three different denominators','Tres denominadores distintos')
    f.text(20,95,'40 test images / imágenes de prueba',15,TEAL)
    for i,(label,n,col) in enumerate([('Correct / Correctas',24,TEAL),('Wrong / Incorrectas',6,RED),('No answer / Sin respuesta',10,MUTED)]):
        y=130+i*48;f.text(20,y,label,14,col);f.rect(20,y+8,280*n/40,16,col,rx=0);f.text(316,y+22,str(n),15,col)
    f.text(20,290,'Coverage / Cobertura: 30/40 = 75%',14)
    f.text(20,314,'Among answers / Respondidas: 24/30 = 80%',14)
    f.footer('Correct among all images: 24/40 = 60%.','Correctas del total: 24/40 = 60%.')
    save(f,'Worked hypothetical model evaluation: 24 correct + 6 incorrect + 10 unanswered = 40 images. Conditional accuracy excludes unanswered images.','Evaluación hipotética: 24 correctas + 6 incorrectas + 10 sin respuesta = 40. Exactitud condicional excluye las no respondidas.')
    assert len(out)==32
    return out
