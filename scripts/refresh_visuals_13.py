"""Thirty-two original, bilingual microbiology teaching figures.
All numerical examples are hypothetical. Writes Section 13 assets only.
"""
import json,math
from pathlib import Path
from refresh_visuals_1_5 import Figure
from section16_visuals import TEAL,GOLD,MUTED,BLUE,GRID,BG,INK,RED
ROOT=Path(__file__).resolve().parents[1]
PANELS={}

def new(n,en,es):return Figure(n,en,es)
def label(f,x,y,en,es,size=14,anchor='start',color=INK):
    f.text(x,y,en,size,color,anchor);f.text(x,y+18,es,size-1,MUTED,anchor)
def save(f,en,es,caption=None):
    f.footer(en,es)
    c=caption or [en,es]
    PANELS[f's13-l{f.n:02}.html']=f.finish(['Teaching schematic; numerical examples are hypothetical. '+c[0],'Esquema didáctico; ejemplos numéricos hipotéticos. '+c[1]])
def arrow(f,x1,y1,x2,y2,color=GOLD):
    f.line(x1,y1,x2,y2,color)
    a=math.atan2(y2-y1,x2-x1);w=7
    f.path(f'M {x2-w*math.cos(a-.5)} {y2-w*math.sin(a-.5)} L{x2} {y2} L{x2-w*math.cos(a+.5)} {y2-w*math.sin(a+.5)}',stroke=color)
def node(f,x,y,w,en,es,color=TEAL):
    f.rect(x,y,w,48,'#103c4b',color);label(f,x+w/2,y+20,en,es,14,'middle',color)
def equation(n,en,es,formula,defs,example,note):
    f=new(n,en,es)
    for i,line in enumerate(formula):f.text(190,96+27*i,line,21 if len(line)<30 else 17,GOLD,'middle')
    y=150
    for a,b in defs:label(f,20,y,a,b);y+=45
    for i,line in enumerate(example):f.text(190,278+27*i,line,20 if len(line)<32 else 17,TEAL,'middle')
    save(f,*note)
def bars(f,rows,maxvalue,unit,y=128,step=63):
    for i,(en,es,v) in enumerate(rows):
        yy=y+i*step;label(f,20,yy,en,es,13)
        f.rect(160,yy-10,150,19,GRID,rx=0);f.rect(160,yy-10,150*v/maxvalue,19,TEAL if i%2==0 else BLUE,rx=0);f.text(353,yy+4,str(v),15,GOLD,'end')
    f.text(190,320,unit,14,MUTED,'middle')
def plot(f,series,xlabels,ymax,ymin=0,ytop=118,ybottom=275):
    for v in [ymin,(ymin+ymax)/2,ymax]:
        y=ybottom-(v-ymin)/(ymax-ymin)*(ybottom-ytop);f.line(52,y,338,y,GRID,1);f.text(43,y+4,f'{v:g}',12,MUTED,'end')
    f.line(52,ytop,52,ybottom,MUTED);f.line(52,ybottom,338,ybottom,MUTED)
    for values,color in series:
        prev=None
        for i,v in enumerate(values):
            x=52+i*286/(len(values)-1);y=ybottom-(v-ymin)/(ymax-ymin)*(ybottom-ytop)
            if prev:f.line(*prev,x,y,color)
            f.circle(x,y,4,color)
            if not (f.n==28 and i==0 and color==BLUE):f.text(x,y+20 if f.n==28 and color==BLUE else y-10,f'{v:g}',14,color,'middle')
            prev=(x,y)
    for i,lab in enumerate(xlabels):f.text(52+i*286/(len(xlabels)-1),297,lab,13,INK,'middle')

# 1: several cellular lineages versus an acellular particle.
f=new(1,'Microbes are not one lineage','Microbios no son un solo linaje')
for x,en,es in [(80,'Bacteria','Bacterias'),(190,'Archaea','Arqueas'),(300,'Eukaryotes','Eucariotas')]:
    f.circle(x,124,31,GRID,TEAL);f.path(f'M{x-15} 120 Q{x} 104 {x+14} 122 Q{x} 141 {x-14} 126',stroke=GOLD);label(f,x,180,en,es,14,'middle')
f.circle(75,270,17,BG,GOLD)
for a in range(0,360,45):
    r=math.radians(a);f.line(75+17*math.cos(r),270+17*math.sin(r),75+25*math.cos(r),270+25*math.sin(r),GOLD)
label(f,120,262,'Virus: acellular','Virus: acelular',16)
save(f,'Shape alone does not establish function.','Forma sola no demuestra función.')

# 2: energy x carbon matrix, preserving the distinct requirements.
f=new(2,'Separate energy from carbon','Separa energía de carbono')
label(f,190,86,'Carbon source / Fuente de carbono','Inorganic or organic / Inorgánico u orgánico',13,'middle',TEAL)
label(f,182,130,'Inorganic C','C inorgánico',13,'middle');label(f,297,130,'Organic C','C orgánico',13,'middle')
label(f,20,188,'Light','Luz',14);label(f,20,268,'Chemistry','Química',14)
for x,y,en,es in [(182,164,'Photoauto-','Fotoauto-'),(297,164,'Photohetero-','Fotohetero-'),(182,244,'Chemoauto-','Quimioauto-'),(297,244,'Chemohetero-','Quimiohetero-')]:
    f.rect(x-55,y,110,66,GRID,TEAL,rx=0);label(f,x,y+20,en,es,13,'middle',GOLD);f.text(x,y+56,'trophy / trofía',12,INK,'middle')
save(f,'Energy source does not specify carbon source.','Fuente de energía no define la de carbono.')

# 3: carbon routing and a return path.
f=new(3,'Trace a microbial carbon pathway','Sigue una ruta del carbono microbiano')
node(f,35,82,310,'Dissolved organic matter','Materia orgánica disuelta');node(f,35,170,310,'Heterotrophic microbes','Microbios heterótrofos');node(f,35,258,310,'Small grazers','Pequeños consumidores');arrow(f,190,130,190,170);arrow(f,190,218,190,258)
f.path('M345 194 L363 194 L363 106 L345 106',stroke=BLUE);arrow(f,363,106,345,106,BLUE)
save(f,'Lysis can return cell material to the water.','Lisis puede devolver material celular al agua.')

# 4: parallel nitrogen transformations with conditions, not a false single chain.
f=new(4,'Different nitrogen transformations','Transformaciones distintas de nitrógeno')
for y,en,es,eq,condition in [(84,'Fixation','Fijación','N₂ → NH₄⁺','Adds fixed N / Añade N fijado'),(166,'Nitrification','Nitrificación','NH₄⁺ → NO₂⁻ → NO₃⁻','O₂ required / Requiere O₂'),(248,'Denitrification / anammox','Desnitrificación / anammox','Fixed N → N₂','Low O₂ / O₂ bajo')]:
    label(f,20,y,en,es,14);f.text(350,y+7,eq,16,GOLD,'end');f.text(190,y+51,condition,14,TEAL,'middle')
save(f,'Arrows name transformations, not balanced reactions.','Flechas indican cambios, no reacciones balanceadas.')

# 5 retains the original population arithmetic.
equation(5,'Gains differ from net change','Entradas difieren de cambio neto',['N₁ = N₀ + gains − losses'],[('N₀ = 100 cells; gains = 40','N₀ = 100 células; entradas = 40'),('Losses = 30 cells; closed example','Pérdidas = 30 células; ejemplo cerrado')],['100 + 40 − 30 = 110','100 × (110 − 100)/100 = 10%'],('Net increase is 10%; production was 40 cells.','Aumento neto 10%; producción fue 40 células.'))

# 6 depicts partners as distinct entities around a host.
f=new(6,'A host has distinct microbial partners','Hospedador y socios microbianos distintos')
for x,y,col in [(90,104,GOLD),(295,104,BLUE),(190,299,MUTED)]:f.line(190,196,x,y,col)
node(f,20,80,140,'Algal symbionts','Simbiontes algales',GOLD)
node(f,230,80,130,'Bacteria','Bacterias',BLUE)
node(f,110,275,160,'Other microbes','Otros microbios',MUTED)
f.circle(190,196,54,GRID,TEAL);label(f,190,190,'Coral animal','Animal coralino',14,'middle',TEAL)
save(f,'Close association does not prove mutual benefit.','Asociación cercana no prueba beneficio mutuo.')

# 7 an illustrative two-factor comparison makes confounding visible.
f=new(7,'Separate two changing drivers','Separa dos factores que cambian')
label(f,20,80,'Hypothetical growth index','Índice hipotético de crecimiento',14)
for x,y,text,col in [(140,175,'8',TEAL),(280,175,'12',GOLD),(140,250,'10',TEAL),(280,250,'7',GOLD)]:
    f.rect(x-44,y-28,88,55,GRID,col);f.text(x,y+7,text,24,col,'middle')
label(f,140,115,'Low nutrient','Nutriente bajo',12,'middle');label(f,280,115,'High nutrient','Nutriente alto',12,'middle');label(f,20,168,'Cool','Frío',13);label(f,20,258,'Warm','Cálido',13)
save(f,'Warming has different effects in these two columns.','Calentar tiene distinto efecto en las dos columnas.')

# 8–9 concentration and complementary tools.
equation(8,'Count per examined volume','Conteo por volumen examinado',['C = n / V'],[('n = 240 cells; V = 0.02 mL','n = 240 células; V = 0,02 mL'),('C: cell concentration (cells/mL)','C: concentración celular (células/mL)')],['240 / 0.02 = 12,000 cells/mL','12.000 células/mL'],('No dilution or processing correction in this example.','Ejemplo sin corrección de dilución ni procesado.'))
f=new(9,'Tools produce different evidence','Herramientas producen distintas pruebas')
for yy,en,es,outen,outes in [(100,'Microscope','Microscopio','Visible features','Rasgos visibles'),(180,'Cytometer','Citómetro','Optical signals','Señales ópticas'),(260,'Genetic assay','Análisis genético','Selected sequences','Secuencias elegidas')]:
    node(f,20,yy-20,130,en,es);node(f,210,yy-20,150,outen,outes);arrow(f,150,yy+4,210,yy+4)
save(f,'A targeted assay does not inventory every organism.','Análisis dirigido no registra todos los organismos.')

# 10 independent units versus repeat readings.
f=new(10,'Samples and readings are different','Muestras y lecturas son distintas')
label(f,20,89,'Independent samples','Muestras independientes',15)
for i in range(3):
    x=70+i*120;f.rect(x-18,126,36,38,GRID,TEAL);f.text(x,151,chr(65+i),16,TEAL,'middle')
label(f,20,198,'Repeated readings of sample A','Lecturas repetidas de muestra A',15)
f.rect(45,234,48,45,GRID,TEAL);f.text(69,263,'A',18,TEAL,'middle')
for i in range(3):
    y=232+i*34;arrow(f,93,256,215,y);f.text(230,y+5,f'A{i+1}',16,GOLD)
save(f,'A blank checks contamination; it is not a field replicate.','Blanco evalúa contaminación, no réplica de campo.')

# 11 missingness semantics in an actual record.
f=new(11,'Keep three data states distinct','Conserva tres estados de datos distintos')
for y,code,en,es in [(112,'0','Observed count is zero','Conteo observado es cero'),(192,'ND','Target not detected','Objetivo no detectado'),(272,'—','Missing: no usable observation','Dato faltante: sin observación')]:
    f.rect(20,y-28,55,45,GRID,TEAL);f.text(47,y,code,22,GOLD,'middle');label(f,95,y-9,en,es,15)
save(f,'Retain volume, method and detection conditions.','Conserva volumen, método y límites de detección.')

# 12 preserves 20/100 versus 20/200 and reveals the denominator.
f=new(12,'A denominator can change the share','El denominador puede cambiar proporción')
label(f,20,88,'Same taxon count: 20 cells','Mismo conteo del taxón: 20 células',15)
bars(f,[('A: 20/100','20 de 100',20),('B: 20/200','20 de 200',10)],25,'% of all cells / % de todas las células',151,83)
save(f,'The share halved; the taxon count did not.','Proporción bajó a mitad; conteo del taxón no.')

# 13 a deliberately schematic habitat station map.
f=new(13,'Map habitat as well as position','Mapea hábitat además de posición')
f.rect(30,89,320,226,'#103c4b',GRID);f.path('M30 237 Q85 221 137 245 T240 238 T350 248 L350 315 L30 315 Z',color='#284f47',stroke=TEAL)
label(f,40,114,'Water habitat','Hábitat acuático',13);label(f,40,282,'Attached surface','Superficie adherida',13)
for x,y,s,col in [(180,140,'A',BLUE),(250,170,'B',BLUE),(307,128,'C',BLUE),(166,245,'D',GOLD),(240,245,'E',GOLD),(312,247,'F',GOLD)]:
    f.circle(x,y,7,col);f.text(x+12,y+5,s,16,col)
f.text(190,208,'Unsampled / Sin muestrear',13,MUTED,'middle')
save(f,'A–C are water; D–F are attached-surface samples.','A–C: agua; D–F: muestras de superficie adherida.')

# 14 timescale diagrams do not invent a measured time series.
f=new(14,'Sampling must resolve the timescale','Muestreo debe resolver escala temporal')
for i,(en,es,kind) in enumerate([('Hours','Horas','day'),('Months','Meses','season'),('Years','Años','trend')]):
    y=124+i*82;label(f,20,y-7,en,es,14);f.line(120,y+15,350,y+15,GRID)
    points=[]
    for j in range(51):
        xx=120+j*4.6;v=15*math.sin(j*math.pi/12.5) if kind=='day' else 15*math.sin(j*math.pi/25) if kind=='season' else 12-j*.45;points.append((xx,y-v))
    for a,b in zip(points,points[1:]):f.line(*a,*b,TEAL,2)
save(f,'Schematic patterns; two visits cannot establish a cycle.','Patrones esquemáticos; dos visitas no prueban ciclo.')

# 15–17 exact existing worked examples and plots.
f=new(15,'Show spread alongside the mean','Muestra dispersión junto a media')
label(f,20,88,'Mean = (8 + 10 + 12)/3 = 10','Media = (8 + 10 + 12)/3 = 10',14)
bars(f,[('Sample A','Muestra A',8),('Sample B','Muestra B',10),('Sample C','Muestra C',12)],12,'cells/mL · células/mL',140,54)
save(f,'Range = 12 − 8 = 4 cells/mL; independent samples.','Rango = 12 − 8 = 4 células/mL; muestras independientes.')
equation(16,'Convert units before scaling volume','Convierte unidades antes de escalar',['1 L = 1,000 mL','N = C × V'],[('C = 100 cells/mL = 100,000 cells/L','C = 100 células/mL = 100.000 células/L'),('V = 2 L; uniform concentration assumed','V = 2 L; concentración uniforme supuesta')],['100,000 × 2 = 200,000 cells','200.000 células'],('Unit conversion does not prove spatial uniformity.','Convertir unidades no prueba uniformidad espacial.'))
f=new(17,'Explore a doubling model','Explora modelo de duplicación')
label(f,20,88,'N = N₀ × 2ᵏ; N₀ = 50 cells','N = N₀ × 2ᵏ; N₀ = 50 células',14)
plot(f,[([50,100,200,400],TEAL)],['0','1','2','3'],450);f.text(190,325,'Doublings k / Duplicaciones k',14,MUTED,'middle')
save(f,'Assumes no losses, transport or resource limits.','Supone ausencia de pérdidas, transporte y límites.')

# 18 evidence streams must not be confused.
f=new(18,'Different questions need different tests','Preguntas distintas requieren pruebas')
for yy,en,es,need,nes in [(100,'Which organism?','¿Qué organismo?','Identification','Identificación'),(180,'How much toxin?','¿Cuánta toxina?','Toxin measurement','Medición de toxina'),(260,'Oxygen depletion?','¿Déficit de oxígeno?','Oxygen record','Registro de oxígeno')]:
    label(f,20,yy,en,es,14);arrow(f,165,yy,205,yy);label(f,215,yy,need,nes,14,color=GOLD)
save(f,'An educational count is not an official safety decision.','Conteo educativo no es decisión oficial de seguridad.')

# 19 direct biomass accounting rather than a claimed unique bloom cause.
f=new(19,'A bloom has multiple gains and losses','Floración tiene varios aportes y pérdidas')
node(f,100,167,180,'Bloom abundance','Abundancia de floración')
label(f,30,98,'Growth','Crecimiento',14);label(f,230,98,'Incoming cells','Células entrantes',14);arrow(f,65,124,138,167);arrow(f,283,124,240,167)
label(f,30,292,'Mortality / grazing','Muerte / consumo',13);label(f,235,292,'Outgoing cells','Células salientes',13);arrow(f,138,215,65,268);arrow(f,240,215,283,268)
save(f,'Nutrients and transport can both matter; test sources.','Nutrientes y transporte importan; evalúa fuentes.')

# 20 a chemical profile separates sediment from overlying water.
f=new(20,'Oxygen can change across sediment','Oxígeno puede cambiar en sedimento')
label(f,20,88,'Hypothetical oxygen profile (mg/L)','Perfil hipotético de oxígeno (mg/L)',14)
f.rect(80,210,260,104,'#284f47',rx=0);f.line(80,210,340,210,GOLD,1,True)
f.line(80,144,340,144,MUTED);f.line(80,144,80,310,MUTED)
for value in [0,3,6]:f.text(80+value*43.3,135,str(value),13,MUTED,'middle')
pts=[(340,166),(310,195),(210,235),(80,282)]
for a,b in zip(pts,pts[1:]):f.line(*a,*b,TEAL)
label(f,20,165,'Water','Agua',12);label(f,20,258,'Sediment','Sedimento',12)
save(f,'Vertical position is schematic, not a measured depth.','Posición vertical esquemática, no profundidad medida.')

# 21 attached cells on macroalgae, explicitly non-diagnostic.
f=new(21,'Some microbes live on surfaces','Algunos microbios viven en superficies')
f.path('M190 305 Q167 254 193 202 Q214 151 187 99',stroke=TEAL,w=7)
for y,side in [(140,-1),(180,1),(225,-1),(270,1)]:
    x=190+side*70;f.path(f'M190 {y+20} Q{x} {y+17} {x} {y-25} Q190 {y-20} 190 {y+20} Z',color='#286c59',stroke=TEAL)
for x,y in [(119,127),(245,169),(120,216),(244,251)]:f.circle(x,y,7,GOLD)
label(f,20,89,'Macroalgal substrate','Sustrato de macroalga',14)
label(f,240,291,'Attached cells','Células adheridas',13,'middle',GOLD)
save(f,'Gambierdiscus example; shapes are not diagnostic.','Ejemplo Gambierdiscus; formas no diagnósticas.')

# 22 management boundaries and flow on the same schematic map.
f=new(22,'Water crosses management boundaries','Agua cruza límites de gestión')
f.path('M30 90 L350 90 L350 186 Q255 172 180 202 T30 182 Z',color='#284f47',stroke=TEAL)
f.path('M65 99 Q130 135 170 182 Q210 225 303 257',stroke=BLUE,w=5);arrow(f,260,246,304,257,BLUE)
f.line(230,82,230,322,GOLD,2,True)
label(f,35,123,'Watershed','Cuenca',14);label(f,40,268,'Bay water','Agua de bahía',14);label(f,253,113,'Boundary','Límite',13)
f.circle(164,220,6,TEAL);f.circle(289,281,6,TEAL);f.text(176,224,'A',14,TEAL);f.text(301,285,'B',14,TEAL)
save(f,'Schematic flow and stations; not a geographic map.','Flujo y estaciones esquemáticos; no mapa geográfico.')

# 23 exact original days and missing event, now a time-series diagram.
f=new(23,'A short event can fall between visits','Evento breve puede ocurrir entre visitas')
label(f,20,88,'Event present / Evento presente','Hypothetical timing / Tiempo hipotético',14)
x=lambda day:48+(day-1)*40
f.line(48,267,328,267,MUTED);f.line(48,140,48,267,MUTED)
f.path(f'M48 260 L{x(3)} 260 L{x(3)} 160 L{x(4)} 160 L{x(4)} 260 L328 260',stroke=GOLD,w=3)
for day in range(1,9):f.text(x(day),288,str(day),13,INK,'middle')
for day in [1,8]:
    f.circle(x(day),260,6,TEAL);f.line(x(day),127,x(day),247,TEAL,1,True)
label(f,250,171,'Days 3–4: event','Días 3–4: evento',14,'middle',GOLD)
f.text(190,322,'Day / Día',14,MUTED,'middle')
save(f,'Visits on days 1 and 8 miss the event on days 3–4.','Visitas días 1 y 8 pierden evento de días 3–4.')

# 24 explicit measurement-to-inference mapping.
f=new(24,'Match indicator to its limited meaning','Relaciona indicador y significado limitado')
for y,en,es,meaning,ms in [(100,'Enterococci','Enterococos','Fecal indicator','Indicador fecal'),(180,'Chlorophyll','Clorofila','Pigment quantity','Cantidad de pigmento'),(260,'Cell count','Conteo celular','Named counted group','Grupo contado indicado')]:
    label(f,20,y,en,es,14);arrow(f,150,y,190,y);label(f,205,y,meaning,ms,14,color=GOLD)
save(f,'None is a complete inventory of hazards.','Ninguno es inventario completo de riesgos.')

# 25 hypothetical interaction compares observed with additive expectation.
f=new(25,'Test an interaction instead of assuming it','Evalúa interacción en vez de suponerla')
label(f,20,88,'Response change, arbitrary units','Cambio de respuesta, unidades arbitrarias',13)
bars(f,[('Factor A alone','Solo factor A',2),('Factor B alone','Solo factor B',3),('Together observed','Juntos observados',8)],10,'Additive expectation / Esperanza aditiva: 2+3=5',141,53)
save(f,'8 differs from 5 in this example; effects can vary.','8 difiere de 5 aquí; efectos pueden variar.')

# 26 original load calculation.
equation(26,'Concentration times flow gives load','Concentración por caudal da carga',['Load / Carga = C × Q'],[('C = 2 mg/L: concentration','C = 2 mg/L: concentración'),('Q = 100 L/s: water flow','Q = 100 L/s: caudal de agua')],['2 mg/L × 100 L/s = 200 mg/s'],('Match the time and conditions of both measurements.','Iguala tiempo y condiciones de ambas mediciones.'))

# 27 an action and three measurable outcomes, not a generic checklist.
f=new(27,'Track a defined conservation pathway','Sigue una ruta de conservación definida')
node(f,45,82,290,'Reduce a nutrient source','Reduce fuente de nutrientes');node(f,45,171,290,'Measure load reaching the coast','Mide carga que llega a costa');node(f,45,260,290,'Track oxygen and community response','Sigue oxígeno y respuesta comunitaria');arrow(f,190,130,190,171);arrow(f,190,219,190,260)
save(f,'Compare baseline and references; rainfall can confound.','Compara base y referencias; lluvia puede confundir.')

# 28 both series and preserved difference-in-differences calculation.
f=new(28,'Compare changes at two sites','Compara cambios en dos sitios')
f.text(20,87,'Intervention / Intervención',13,TEAL);f.text(20,105,'Reference / Referencia',13,BLUE)
plot(f,[([10,16],TEAL),([10,13],BLUE)],['Before','After'],20,ytop=140,ybottom=259)
f.text(52,313,'Antes',12,MUTED,'middle');f.text(338,313,'Después',12,MUTED,'middle');f.text(190,335,'(16−10) − (13−10) = 3 units · unidades',15,GOLD,'middle')
save(f,'A fictional score; this contrast alone is not causation.','Puntuación ficticia; contraste solo no prueba causa.')

# 29 both counting and mass preserve the changed ranking.
f=new(29,'Counts and biomass can rank differently','Conteo y biomasa pueden ordenar distinto')
label(f,20,88,'Biomass = count × mass per cell','Biomasa = conteo × masa por célula',14)
label(f,20,145,'Group A: 100 × 1 = 100','Grupo A: 100 × 1 = 100',15)
label(f,20,204,'Group B: 10 × 20 = 200','Grupo B: 10 × 20 = 200',15)
f.rect(55,262,100,30,TEAL,rx=0);f.rect(55,302,200,25,BLUE,rx=0);f.text(173,282,'A: 100',15,TEAL);f.text(271,320,'B: 200',15,BLUE)
save(f,'Bars show biomass in arbitrary mass units.','Barras muestran biomasa en unidades arbitrarias.')

# 30 layers of evidence, no implicit assertion that DNA guarantees expression.
f=new(30,'Evidence layers are not interchangeable','Capas de evidencia no intercambiables')
for yy,en,es,out,outs in [(100,'DNA','ADN','Genetic potential','Potencial genético'),(180,'RNA','ARN','Expression evidence','Prueba de expresión'),(260,'Process assay','Medición de proceso','Rate under conditions','Tasa bajo condiciones')]:
    label(f,20,yy,en,es,15);arrow(f,144,yy,185,yy);label(f,200,yy,out,outs,14,color=GOLD)
save(f,'A gene or transcript alone does not measure a rate.','Gen o transcrito solo no mide una tasa.')

# 31 named data origins stay visibly distinct.
f=new(31,'Preserve the origin of each record','Conserva origen de cada registro')
for yy,en,es,out,outs in [(100,'Expedition photo','Foto de expedición','Direct observation','Observación directa'),(180,'Agency sample','Muestra de agencia','Third-party result','Resultado de tercero'),(260,'Classroom model','Modelo de clase','Hypothetical example','Ejemplo hipotético')]:
    label(f,20,yy,en,es,14);arrow(f,165,yy,195,yy);label(f,210,yy,out,outs,14,color=GOLD)
save(f,'Shared fields: place, time, method, units and source.','Campos comunes: lugar, hora, método, unidades, fuente.')

# 32 twenty discrete targets preserve recall example; no false-positive estimate.
f=new(32,'Recall counts known targets found','Sensibilidad cuenta objetivos detectados')
label(f,20,88,'20 labeled target images','20 imágenes objetivo etiquetadas',15)
for i in range(20):
    x=54+(i%5)*68;y=146+(i//5)*37;f.rect(x-14,y-13,28,26,TEAL if i<18 else BG,TEAL if i<18 else RED);f.text(x,y+5,'•' if i<18 else '×',16,BG if i<18 else RED,'middle')
f.text(190,316,'18/20 × 100 = 90%',23,GOLD,'middle')
save(f,'False positives need a separate set of non-targets.','Falsos positivos requieren conjunto de no objetivos.')

if __name__=='__main__':
    assert len(PANELS)==32
    (ROOT/'content/learn-header-visuals-13.json').write_text(json.dumps({'section':13,'panels':PANELS},ensure_ascii=False,indent=2)+'\n')
    print('Wrote 32 original Section 13 teaching panels.')
