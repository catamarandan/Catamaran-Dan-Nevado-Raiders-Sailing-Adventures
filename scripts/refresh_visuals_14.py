"""Deterministic, bilingual, lesson-specific marine-botany teaching panels.
Schematic drawings and hypothetical examples are explicitly identified.
"""
import json,math,html,textwrap
from pathlib import Path
from section16_visuals import Figure,BG,INK,TEAL,GOLD,MUTED,RED,BLUE,GRID
ROOT=Path(__file__).resolve().parents[1]
PANELS={}

def pair(s):
    x=s.split('|');assert len(x)==2,s;return x

def txt(f,x,y,s,size=15,color=INK,anchor='start',width=340):
    widths={'W':.95,'M':.9,'m':.85,'i':.25,'l':.25,' ': .28,'1':.56}
    estimate=sum(widths.get(c,.56) for c in s)
    size=min(size,width/max(estimate,1));assert size>=12.8,(f.n,s,size)
    f.text(x,y,s,round(size,2),color,anchor)

def fig(n,title):
    en,es=pair(title);f=Figure(n,'','')
    txt(f,20,27,en,17,TEAL);txt(f,20,49,es,14,MUTED)
    return f

def bilingual(f,x,y,s,size=15,color=INK,anchor='start',width=340):
    a,b=pair(s);txt(f,x,y,a,size,color,anchor,width);txt(f,x,y+19,b,max(13,size-1),MUTED,anchor,width)

def save(f,note,caption='Schematic teaching diagram; no field measurements are implied.|Diagrama didáctico esquemático; no representa mediciones de campo.'):
    a,b=pair(note);f.line(20,342,360,342,GRID);y=361
    for s,c in [(a,GOLD),(b,MUTED)]:
        for line in textwrap.wrap(s,47):
            assert y<=412,(f.n,s,y);txt(f,20,y,line,13.5,c);y+=16
    PANELS[f's14-l{f.n:02}.html']=f.finish(pair(caption))

def formula(n,title,eq,defs,calc,note):
    f=fig(n,title)
    for i,s in enumerate([eq] if isinstance(eq,str) else eq):txt(f,190,94+25*i,s,23,GOLD,'middle',320)
    for i,s in enumerate(defs):bilingual(f,20,145+38*i,s,14.5)
    f.rect(20,260,340,70,'#103c4b',GRID);txt(f,32,279,'Example / Ejemplo',13,TEAL)
    for i,s in enumerate([calc] if isinstance(calc,str) else calc):txt(f,190,300+i*21,s,18,GOLD,'middle',316)
    save(f,note,'Hypothetical calculation. Units, boundaries and assumptions define its interpretation.|Cálculo hipotético. Unidades, límites y supuestos definen su interpretación.')

def arrow(f,x1,y1,x2,y2,color=TEAL):
    f.line(x1,y1,x2,y2,color,2);a=math.atan2(y2-y1,x2-x1)
    for d in [-.5,.5]:f.line(x2,y2,x2-8*math.cos(a+d),y2-8*math.sin(a+d),color,2)

def grass(f,x,y,scale=1,color=TEAL,roots=True):
    for dx,h in [(-17,54),(-6,72),(8,61),(20,46)]:
        f.path(f'M{x} {y} Q{x+dx*scale} {y-h*scale*.6} {x+dx*scale} {y-h*scale}',stroke=color,w=3)
    if roots:
        for dx in [-15,0,15]:f.path(f'M{x} {y} Q{x+dx*scale} {y+9*scale} {x+dx*scale} {y+18*scale}',stroke=GOLD,w=1.5)

def kelp(f,x,y,scale=1):
    f.path(f'M{x} {y} Q{x-10*scale} {y-35*scale} {x+4*scale} {y-73*scale}',stroke=GOLD,w=3)
    for k in range(4):
        yy=y-(15+14*k)*scale;dx=(-1 if k%2 else 1)*27*scale
        f.path(f'M{x} {yy} Q{x+dx} {yy-20*scale} {x+dx} {yy-2*scale} Q{x+dx/2} {yy+6*scale} {x} {yy}',color=TEAL,stroke=TEAL,w=1)
    for dx in [-12,0,12]:f.line(x,y,x+dx*scale,y+7*scale,GOLD)

def axis(f,x0,y0,x1,y1):
    f.line(x0,y0,x0,y1,MUTED,1);f.line(x0,y1,x1,y1,MUTED,1)

f=fig(1,'Three distinct biological groups|Tres grupos biológicos distintos')
grass(f,70,140,.7);bilingual(f,132,105,'Seagrass: flowering plant|Pasto marino: planta con flores',15);bilingual(f,132,145,'Roots and rhizomes|Raíces y rizomas',14)
kelp(f,70,238,.8);bilingual(f,132,203,'Kelp: brown alga|Kelp: alga parda',15);bilingual(f,132,243,'Holdfast; no flowers|Disco de fijación; sin flores',14)
for x in [37,53,69,85]:f.circle(x,306,8,TEAL)
bilingual(f,132,292,'Cyanobacteria: bacteria|Cianobacterias: bacterias',15)
save(f,'Shared habitat does not imply shared ancestry.|Compartir hábitat no implica mismo linaje.')

f=fig(2,'A balanced photosynthesis summary|Resumen balanceado de fotosíntesis')
f.circle(75,112,22,GOLD);bilingual(f,112,102,'Light energy|Energía luminosa',15)
grass(f,190,252,1.3);arrow(f,100,143,171,190,GOLD)
bilingual(f,25,175,'6 CO₂ + 6 H₂O|6 CO₂ + 6 H₂O',14);arrow(f,75,207,150,224)
bilingual(f,245,185,'6 O₂|6 O₂',17);arrow(f,222,211,285,211)
txt(f,190,295,'6 CO₂ + 6 H₂O + light / luz',18,GOLD,'middle')
txt(f,190,321,'→ C₆H₁₂O₆ + 6 O₂',21,GOLD,'middle')
save(f,'Balanced summary, not a reaction-rate model.|Resumen balanceado, no modelo de tasa.')

f=fig(3,'Habitats in a coastal cross-section|Hábitats en un perfil costero')
f.rect(20,125,340,168,'#103c4b',rx=0);f.line(20,125,360,125,BLUE)
f.path('M20 290 L235 290 L285 122 L360 97 L360 330 L20 330 Z',GRID,GRID)
for x,y in [(60,160),(100,184),(170,157),(205,202)]:f.circle(x,y,4,GOLD)
kelp(f,65,282,.62);grass(f,190,281,.65);grass(f,326,109,.50)
bilingual(f,30,82,'Plankton suspended in water|Plancton suspendido en agua',14)
f.line(145,105,145,155,GOLD)
bilingual(f,25,305,'Bottom producers|Productores del fondo',14)
bilingual(f,218,225,'Wetland plants|Plantas de humedal',14,width=140)
save(f,'A schematic habitat map, not a tidal profile.|Mapa de hábitats, no perfil de mareas.')

f=fig(4,'Shoots can share one rhizome|Brotes pueden compartir un rizoma')
for x in [80,190,300]:grass(f,x,189,.9)
f.line(50,190,330,190,GOLD,5)
bilingual(f,190,85,'Three shoots; one connected clone|Tres brotes; un clon conectado',16,anchor='middle')
bilingual(f,190,224,'Rhizome / vegetative spread|Rizoma / propagación vegetativa',15,anchor='middle')
f.circle(75,290,7,GOLD);arrow(f,95,310,222,310)
bilingual(f,190,269,'Seed → new seedling|Semilla → nueva plántula',14,anchor='middle');grass(f,278,315,.45)
save(f,'Shoot counts do not equal genetic individuals.|Brotes contados no equivalen a individuos genéticos.')

formula(5,'Close a fixed-plot count balance|Cierra un balance en parcela fija','N₁ = N₀ + G − L',['N₀, N₁: initial and final shoot counts|N₀, N₁: conteos inicial y final de brotes','G: gained shoots; L: lost shoots|G: brotes incorporados; L: perdidos'],['80 + 15 − 5 = 90','ΔN = 90 − 80 = +10'],'Same plot, interval and counting rules.|Misma parcela, intervalo y reglas de conteo.')

f=fig(6,'Two effects of grazing|Dos efectos del pastoreo')
bilingual(f,20,85,'Direct leaf consumption|Consumo directo de hojas',16)
f.rect(20,118,130,55,'#103c4b',TEAL);f.rect(230,118,130,55,'#103c4b',TEAL)
bilingual(f,85,140,'Grazers|Herbívoros',16,anchor='middle',width=120)
bilingual(f,295,140,'Leaf tissue|Tejido foliar',16,anchor='middle',width=120)
arrow(f,152,145,228,145,RED);txt(f,190,134,'−',23,RED,'middle')
bilingual(f,20,205,'Indirect release from shading|Alivio indirecto de la sombra',16)
for x,s in [(70,'Grazers|Herbívoros'),(190,'Epiphytes|Epífitos'),(310,'Leaf light|Luz foliar')]:
    f.rect(x-49,236,98,57,'#103c4b',TEAL);bilingual(f,x,259,s,14,anchor='middle',width=90)
for a,b in [(121,139),(241,259)]:arrow(f,a,265,b,265,RED);txt(f,(a+b)/2,253,'−',21,RED,'middle')
txt(f,190,323,'(−) × (−) → +',23,GOLD,'middle')
save(f,'Potential benefits depend on species and density.|Beneficios posibles dependen de especie y densidad.')

f=fig(7,'Depth and clarity change canopy light|Profundidad y claridad cambian luz')
txt(f,190,83,'I(z)/I₀ = exp(−kz)',21,GOLD,'middle')
txt(f,20,106,'k: attenuation / atenuación (1/m)',14)
x0,x1,y0,y1=72,340,136,258;axis(f,x0,y0,x1,y1)
for value in [0,50,100]:x=x0+value/100*(x1-x0);f.line(x,y0,x,y1,GRID,1);txt(f,x,279,str(value),13,MUTED,'middle')
for z in [0,1.5,3]:y=y0+z/3*(y1-y0);txt(f,60,y+4,str(z),13,MUTED,'end');f.line(x0,y,x1,y,GRID,1)
for k,c in [(.35,TEAL),(.9,GOLD)]:
    pts=[(x0+math.exp(-k*z/20)*(x1-x0),y0+z/20/3*(y1-y0)) for z in range(61)]
    f.path(' '.join(('M' if i==0 else 'L')+f'{x:.2f} {y:.2f}' for i,(x,y) in enumerate(pts)),stroke=c)
txt(f,20,125,'z (m)',13,MUTED);txt(f,190,301,'I / I₀ (%)',14,TEAL,'middle');txt(f,170,125,'k = 0.35',13,TEAL,'middle');txt(f,280,125,'k = 0.90',13,GOLD,'middle')
txt(f,190,325,'z = 3 m → 35% / 6.7%',18,GOLD,'middle')
save(f,'Hypothetical constant k; excludes canopy shade.|k hipotético constante; omite sombra del dosel.')

f=fig(8,'Cover and density use different units|Cobertura y densidad usan unidades')
for i in range(100):f.circle(32+(i%10)*14,94+(i//10)*14,3,TEAL if i<36 else GRID)
f.rect(208,85,140,140,'none',MUTED,rx=0)
for i in range(20):grass(f,222+i%5*26,111+i//5*32,.22,roots=False)
bilingual(f,95,250,'36 / 100 hits|36 / 100 aciertos',15,anchor='middle',width=155)
bilingual(f,278,250,'20 shoots / 0.25 m²|20 brotes / 0,25 m²',15,anchor='middle',width=163)
txt(f,95,307,'36%',27,GOLD,'middle');txt(f,278,307,'80 /m²',27,GOLD,'middle')
save(f,'Cover, shoot density and biomass are distinct.|Cobertura, densidad y biomasa son distintas.')

f=fig(9,'Match an instrument to its measurement|Relaciona instrumento y medición')
f.rect(31,87,72,62,'none',TEAL,rx=0);grass(f,67,142,.55,roots=False)
bilingual(f,125,106,'Quadrat → cover and density|Cuadrante → cobertura y densidad',15,width=235)
f.circle(66,211,31,'none',TEAL);f.circle(61,210,11,GOLD);f.line(88,234,106,251,TEAL,5)
bilingual(f,125,202,'Microscope → cell features|Microscopio → rasgos celulares',15,width=235)
f.rect(53,284,28,24,GOLD);f.rect(23,284,25,24,BLUE);f.rect(86,284,25,24,BLUE)
bilingual(f,125,290,'Satellite → spatial signal|Satélite → señal espacial',15,width=235)
save(f,'Signals need calibration and interpretation.|Señales requieren calibración e interpretación.')

f=fig(10,'Place independent quadrats across a site|Sitúa cuadrantes independientes')
f.rect(30,86,320,180,'#103c4b',GRID,rx=0)
f.path('M40 210 Q90 100 175 130 Q280 90 340 210 L340 250 L40 250 Z','#155348','#155348')
for i,(x,y) in enumerate([(55,107),(167,105),(111,205),(284,214)],1):f.rect(x,y,34,34,'none',GOLD,rx=0);txt(f,x+17,y+24,str(i),16,GOLD,'middle')
bilingual(f,190,290,'Four locations → n = 4 field units|Cuatro lugares → n = 4 unidades',15,anchor='middle')
save(f,'Rescoring one photo does not add field samples.|Reevaluar una foto no añade muestras de campo.')

f=fig(11,'Keep distinct observation states|Conserva estados de observación')
for y,num,title in [(93,'0','Observed bare area|Área desnuda observada'),(173,'NA','Missing photograph|Fotografía faltante'),(253,'?','Visible but unidentified|Visible pero sin identificar')]:
    f.rect(20,y,340,65,'#103c4b',GRID);txt(f,59,y+42,num,25,GOLD,'middle');bilingual(f,103,y+26,title,15,width=246)
save(f,'A missing record is not a measured zero.|Un dato faltante no es un cero medido.')

f=fig(12,'Percentage points and relative change|Puntos porcentuales y cambio relativo')
for y,v,s in [(113,20,'Before / Antes'),(173,30,'After / Después')]:
    txt(f,20,y-12,s,14);f.rect(20,y,300,22,GRID,rx=0);f.rect(20,y,300*v/40,22,TEAL,rx=0);txt(f,330,y+18,f'{v}%',15,GOLD)
for v in [0,20,40]:txt(f,20+v/40*300,220,str(v)+'%',13,MUTED,'start' if v==0 else 'middle')
txt(f,190,247,'30% − 20% = +10 pp',22,GOLD,'middle')
txt(f,190,279,'(30 − 20) / 20 × 100 = +50%',19,GOLD,'middle')
bilingual(f,190,307,'pp: percentage points|pp: puntos porcentuales',14,anchor='middle')
save(f,'Relative change is undefined at an initial zero.|Cambio relativo indefinido con cero inicial.')

f=fig(13,'Map observed and uncertain habitat|Mapea hábitat observado e incierto')
f.rect(25,85,330,211,'#103c4b',GRID,rx=0)
f.path('M25 85 L94 85 L110 152 L84 223 L71 296 L25 296 Z',GOLD,GOLD)
f.path('M126 106 Q228 83 279 135 L259 240 Q186 278 131 214 Z','#155348',TEAL)
for x in range(269,351,16):f.line(x,157,min(x+30,355),278,MUTED,1)
txt(f,35,110,'Shore',14,BG);txt(f,35,129,'Costa',13,BG)
bilingual(f,195,165,'Visible canopy|Dosel visible',14,anchor='middle',width=148)
bilingual(f,195,204,'Mapped edge|Borde mapeado',14,anchor='middle',width=148)
txt(f,190,321,'Hatching / Rayado: uncertain / incierto',14,MUTED,'middle')
save(f,'Visible canopy edge is not always habitat edge.|Borde visible no siempre es borde del hábitat.')

f=fig(14,'One hypothetical annual sequence|Una secuencia anual hipotética')
txt(f,20,85,'Cover / Cobertura (%)',14,TEAL);axis(f,55,104,345,258)
for v in [0,30,60]:y=258-v/60*154;f.line(55,y,345,y,GRID,1);txt(f,44,y+4,str(v),13,MUTED,'end')
vals=[30,60,40,20];xs=[75,155,235,315]
f.path(' '.join(('M' if i==0 else 'L')+f'{x} {258-v/60*154}' for i,(x,v) in enumerate(zip(xs,vals))),stroke=TEAL)
for x,v,en,es in zip(xs,vals,['Spring','Summer','Autumn','Winter'],['Prim.','Verano','Otoño','Inv.']):
    y=258-v/60*154;f.circle(x,y,4,GOLD);txt(f,x,y+22 if v==60 else y-10,str(v),14,GOLD,'middle');txt(f,x,283,en,13,anchor='middle');txt(f,x,302,es,13,MUTED,'middle')
save(f,'Four dates do not prove a recurring cycle.|Cuatro fechas no prueban un ciclo recurrente.')

f=fig(15,'Same mean, different spatial spread|Igual media, distinta dispersión')
txt(f,20,88,'Cover / Cobertura (%)',14,TEAL)
for y,vals,name,color in [(153,[20,40,60],'A',TEAL),(242,[38,40,42],'B',GOLD)]:
    txt(f,26,y+5,name,18,color);f.line(60,y,340,y,GRID,2)
    for i,v in enumerate(vals):f.circle(60+v/80*280,y+(i-1)*9 if name=='B' else y,5,color)
    txt(f,190,y+34,'20, 40, 60' if name=='A' else '38, 40, 42',15,color,'middle')
for v in [0,40,80]:txt(f,60+v/80*280,115,str(v),13,MUTED,'middle')
txt(f,190,302,'Mean / Media = 40%',16,GOLD,'middle');txt(f,190,326,'Range / Rango: 40 / 4 pp',16,GOLD,'middle')
save(f,'Each set has three independent quadrats.|Cada conjunto tiene tres cuadrantes independientes.')

formula(16,'Scale carbon density to a stock|Escala densidad a reserva de carbono','M_C = D_C × A',['D_C: carbon mass per area (kg C/m²)|D_C: masa de carbono por área (kg C/m²)','A: represented habitat area (m²)|A: área representada del hábitat (m²)'],['2 × 10,000 = 20,000 kg C','1 ha → 20 t C'],'Defined pool at one time; not an annual rate.|Reserva definida en fecha; no es tasa anual.')

f=fig(17,'A half-per-meter transmission model|Modelo de transmisión mitad por metro')
txt(f,190,86,'I(z) = I₀ × 0.5^(z / 1 m)',20,GOLD,'middle')
txt(f,20,110,'z: depth / profundidad; I₀ = 100',14)
txt(f,190,131,'I: relative units / unidades relativas',13,TEAL,'middle')
axis(f,65,145,340,264)
for v in [0,50,100]:y=264-v/100*119;f.line(65,y,340,y,GRID,1);txt(f,55,y+4,str(v),13,MUTED,'end')
points=[(65+z/20/3*275,264-100*.5**(z/20)/100*119) for z in range(61)]
f.path(' '.join(('M' if i==0 else 'L')+f'{x:.2f} {y:.2f}' for i,(x,y) in enumerate(points)),stroke=TEAL)
for z in range(4):txt(f,65+z/3*275,285,str(z),13,MUTED,'middle')
txt(f,190,307,'Depth / Profundidad (m)',14,TEAL,'middle');txt(f,190,330,'100 → 50 → 25 → 12.5',18,GOLD,'middle')
save(f,'Hypothetical transmission, not a species limit.|Transmisión hipotética, no límite de especie.')

formula(18,'Nitrogen removed in a dry harvest|Nitrógeno extraído en cosecha seca','M_N = M_dry × f_N',['M_dry: harvested dry mass (kg)|M_dry: masa seca cosechada (kg)','f_N: measured nitrogen mass fraction|f_N: fracción másica de nitrógeno medida'],['100 kg × 0.02 = 2 kg N'],'Harvested nitrogen is not the complete farm budget.|N cosechado no es balance completo de la granja.')

f=fig(19,'Restoration has several measured outcomes|Restauración tiene varios resultados')
bilingual(f,190,86,'Virginia eelgrass case study|Caso de pastos marinos en Virginia',15,anchor='middle')
for x in [80,190,300]:grass(f,x,205,.95)
f.line(25,207,355,207,GOLD,2)
for x,title in [(75,'Habitat|Hábitat'),(190,'Carbon|Carbono'),(305,'Nitrogen|Nitrógeno')]:
    arrow(f,x,224,x,260);bilingual(f,x,282,title,15,anchor='middle',width=100)
save(f,'Outcomes require suitable habitat and time.|Resultados requieren hábitat apto y tiempo.','Conceptual summary of the lesson’s Virginia restoration case study; no effect sizes or universal success rate are asserted.|Resumen conceptual del caso de restauración de Virginia; no indica magnitudes ni éxito universal.')

f=fig(20,'Contrast vegetation and setting|Contrasta vegetación y ambiente')
for y,kind,en,es in [(128,'kelp','Kelp → rocky attachment','Kelp → fijación en roca'),(224,'grass','Seagrass → submerged sediment','Pasto marino → sedimento sumergido')]:
    (kelp if kind=='kelp' else grass)(f,64,y,.6);bilingual(f,120,y-35,en+'|'+es,15,width=235)
f.line(25,297,103,297,GOLD,3);grass(f,64,295,.52);f.line(20,275,105,275,BLUE)
bilingual(f,120,280,'Wetland plants → tidal flooding|Plantas de humedal → inundación',15,width=235)
save(f,'Broad habitat tendencies vary among species.|Tendencias de hábitat varían entre especies.')

f=fig(21,'Match stress measurements to a basin|Relaciona mediciones con una cuenca')
f.path('M45 99 Q112 74 168 114 Q209 77 328 119 L345 216 Q277 249 235 217 Q165 258 108 212 Q40 229 45 99 Z','#103c4b',TEAL)
f.line(160,112,165,244,GRID,2,True);f.line(235,107,235,217,GRID,2,True)
for x,y,s in [(92,155,'A'),(199,175,'B'),(290,157,'C')]:f.circle(x,y,7,GOLD);txt(f,x,y-18,s,16,GOLD,'middle')
bilingual(f,190,274,'Temperature · salinity · oxygen|Temperatura · salinidad · oxígeno',15,anchor='middle')
txt(f,190,323,'Same place + date / Mismo lugar + fecha',15,TEAL,'middle')
save(f,'Schematic basins, not a geographic Florida map.|Cuencas esquemáticas, no mapa real de Florida.')

f=fig(22,'Equal area, different fragmentation|Igual área, distinta fragmentación')
# Each 26×26 cell represents one equal area unit; both arrangements have 16 cells.
for x0,title in [(27,'Connected|Conectado'),(215,'Fragmented|Fragmentado')]:bilingual(f,x0+67,87,title,15,anchor='middle',width=146)
for r in range(4):
    for c in range(4):f.rect(35+c*26,137+r*26,26,26,TEAL,BG,rx=0)
for r in range(4):
    for c in range(4):f.rect(211+c*34,127+r*34,26,26,TEAL,BG,rx=0)
bilingual(f,190,273,'16 equal cells in each arrangement|16 celdas iguales en cada disposición',15,anchor='middle')
txt(f,190,325,'Area / Área = 16 a',21,GOLD,'middle')
save(f,'Equal area does not imply equal edge or access.|Igual área no implica igual borde ni acceso.')

f=fig(23,'Revisit the same plot across dates|Revisita la misma parcela por fechas')
for x,title,num in [(77,'t₁',3),(190,'t₂',4),(303,'t₃',2)]:
    f.rect(x-44,105,88,105,'none',MUTED,rx=0)
    for i in range(num):grass(f,x-25+i*17,195,.35,roots=False)
    txt(f,x,91,title,19,GOLD,'middle');txt(f,x,238,'A-01',16,TEAL,'middle')
for x1,x2 in [(125,141),(238,254)]:arrow(f,x1,158,x2,158)
bilingual(f,190,281,'Fixed location and comparable framing|Lugar fijo y encuadre comparable',15,anchor='middle')
save(f,'Track method changes and missing dates.|Registra cambios de método y fechas faltantes.')

f=fig(24,'Different indicators describe one meadow|Distintos indicadores de una pradera')
f.rect(28,97,152,155,'none',GRID,rx=0)
for x,y,s in [(57,222,.75),(101,212,1.0),(145,234,.65)]:grass(f,x,y,s,roots=False)
f.line(205,149,205,234,GOLD);f.line(199,149,211,149,GOLD);f.line(199,234,211,234,GOLD)
bilingual(f,223,170,'Height|Altura',15,width=122)
bilingual(f,20,279,'Cover: fraction of area|Cobertura: fracción del área',14)
bilingual(f,20,316,'Density: shoots per area|Densidad: brotes por área',14)
save(f,'No single measure is a universal health score.|Ninguna medida es puntuación universal de salud.')

f=fig(25,'Two pathways that reduce leaf light|Dos rutas que reducen luz foliar')
for x,title in [(100,'Nutrients|Nutrientes'),(280,'Sediment|Sedimento')]:
    bilingual(f,x,88,title,16,anchor='middle',width=150)
    arrow(f,x,121,x,157)
for x,title in [(100,'Epiphyte growth|Crecen epífitos'),(280,'Suspended particles|Partículas suspendidas')]:bilingual(f,x,180,title,14,anchor='middle',width=158)
arrow(f,100,215,173,257);arrow(f,280,215,207,257)
f.rect(72,265,236,59,'#103c4b',TEAL);bilingual(f,190,289,'Less light at the leaf|Menos luz en la hoja',16,anchor='middle',width=220)
save(f,'Mechanisms can coexist; causes need evidence.|Mecanismos pueden coexistir; causas exigen pruebas.')

f=fig(26,'Map a rectangular disturbed strip|Mapea una franja alterada rectangular')
f.rect(24,92,332,134,'#155348',GRID,rx=0)
for x in [45,92,139,186,233,280,327]:grass(f,x,216,.45,roots=False)
f.rect(48,140,284,21.3,RED,rx=0)
f.line(48,123,332,123,GOLD);f.line(48,116,48,130,GOLD);f.line(332,116,332,130,GOLD)
txt(f,190,114,'L = 20 m',17,GOLD,'middle');txt(f,190,241,'W = 1.5 m',17,GOLD,'middle')
txt(f,190,270,'A = L × W',26,GOLD,'middle');txt(f,190,311,'20 × 1.5 = 30 m²',24,GOLD,'middle')
save(f,'Mapped area is not a measured biomass loss.|Área mapeada no es pérdida medida de biomasa.')

f=fig(27,'Link a limiting factor to an action|Relaciona factor limitante y acción')
rows=[('Sediment input|Entrada de sedimento','Reduce source|Reduce la fuente'),('Propeller scars|Cicatrices de hélice','Avoid contact|Evita contacto'),('Poor recruitment|Reclutamiento bajo','Test restoration|Evalúa restauración')]
for i,(left,right) in enumerate(rows):
    y=105+i*77;bilingual(f,92,y,left,14,anchor='middle',width=145);bilingual(f,284,y,right,14,anchor='middle',width=145);arrow(f,166,y+7,208,y+7)
save(f,'Measure the response; an action is not success.|Mide respuesta; actuar no equivale a éxito.')

f=fig(28,'Survival follows the original cohort|Supervivencia sigue cohorte original')
# One symbol represents five original planted units: 16 × 5 = 80; 12 × 5 = 60 alive.
for i in range(16):
    x=49+i%8*40;y=115+i//8*55;f.circle(x,y,11,TEAL if i<12 else GRID,TEAL if i<12 else RED)
txt(f,25,195,'Alive / Vivas',13,TEAL);txt(f,225,195,'Lost / Perdidas',13,RED)
bilingual(f,190,217,'Each symbol = 5 original units|Cada símbolo = 5 unidades originales',14,anchor='middle')
txt(f,190,272,'S = 100 N_alive / N_original',20,GOLD,'middle');txt(f,190,311,'60 / 80 × 100 = 75%',24,GOLD,'middle')
save(f,'Defined follow-up date; new recruits excluded.|Fecha de seguimiento definida; excluye reclutas.')

f=fig(29,'Structure is stronger evidence than color|Estructura informa más que color')
f.circle(65,120,32,'none',TEAL)
for yy in [104,114,124,134]:
    for xx in [48,59,70,81]:f.circle(xx,yy,1.8,TEAL)
bilingual(f,124,110,'Diatom → silica frustule|Diatomea → frústula de sílice',15,width=235)
f.path('M38 224 L57 204 L61 176 M57 204 L82 183 M57 204 L88 226',stroke=RED,w=7)
bilingual(f,124,200,'Coralline alga → CaCO₃|Alga coralina → CaCO₃',15,width=235)
grass(f,65,315,.7);bilingual(f,124,290,'Seagrass → vascular plant|Pasto marino → planta vascular',15,width=235)
save(f,'An alga with calcium carbonate is not a coral.|Alga con carbonato cálcico no es un coral.')

formula(30,'Net primary production is a rate|Producción primaria neta es una tasa','NPP = GPP − Rₐ',['GPP: gross production; Rₐ: producer respiration|GPP: producción bruta; Rₐ: respiración propia','All rates: g C/m²/day|Todas las tasas: g C/m²/día'],['10 − 4 = 6 g C/m²/day','= 6 g C/m²/día'],'Producer respiration only; storage fate is separate.|Solo respiración de productores; destino aparte.')

f=fig(31,'A traceable vegetation observation|Observación vegetal con trazabilidad')
f.rect(35,91,130,119,'#103c4b',TEAL,rx=0);grass(f,99,196,.9,roots=False)
txt(f,100,236,'BR5-014.jpg',15,GOLD,'middle');arrow(f,177,151,215,151)
bilingual(f,231,112,'Record BR5-014|Registro BR5-014',14,width=126)
for y,s in [(166,'Date / Fecha'),(190,'Place / Lugar'),(214,'Method / Método')]:txt(f,225,y,s,14)
bilingual(f,190,282,'Image and row share one identifier|Imagen y fila comparten identificador',15,anchor='middle')
save(f,'Traceable records support classroom comparisons.|Registros trazables permiten comparar entre aulas.')

f=fig(32,'Precision checks positive predictions|Precisión revisa predicciones positivas')
# Fifty predictions: forty confirmed positives, ten false positives.
for i in range(50):f.rect(30+i%10*33,91+i//10*27,25,18,TEAL if i<40 else RED,rx=0)
txt(f,25,229,'Correct / Correctas',13,TEAL);txt(f,218,229,'False / Falsas',13,RED)
bilingual(f,190,249,'40 correct among 50 labeled seagrass|40 correctas entre 50 de pasto marino',14,anchor='middle')
txt(f,190,293,'Precision / Precisión',17,GOLD,'middle');txt(f,190,325,'40 / 50 = 80%',22,GOLD,'middle')
save(f,'Recall also needs counts of missed true positives.|Sensibilidad exige contar positivos omitidos.')

if __name__=='__main__':
    assert len(PANELS)==32
    (ROOT/'content/learn-header-visuals-14.json').write_text(json.dumps({'section':14,'panels':PANELS},ensure_ascii=False,indent=2)+'\n')
    print('Built 32 bilingual Section 14 teaching panels')
