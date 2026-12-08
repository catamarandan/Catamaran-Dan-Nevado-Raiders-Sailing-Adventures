"""32 original bilingual teaching diagrams for marine invertebrates.
Numerical records are explicitly hypothetical. This generator writes only panel JSON.
"""
import json, math
from pathlib import Path
from section16_visuals import Figure, BG, INK, TEAL, GOLD, MUTED, RED, BLUE, GRID

PANEL='#103c4b'
def arrow(f,x1,y1,x2,y2,color=TEAL):
    f.line(x1,y1,x2,y2,color,2)
    a=math.atan2(y2-y1,x2-x1)
    for d in [-.48,.48]:f.line(x2,y2,x2-8*math.cos(a+d),y2-8*math.sin(a+d),color,2)
def label(f,x,y,en,es,size=14,color=INK):
    f.text(x,y,en,size,color,anchor='middle');f.text(x,y+18,es,size-1,MUTED,anchor='middle')
def dots(f,x,y,n,cols=10,r=5,step=18,color=TEAL):
    for i in range(n):f.circle(x+(i%cols)*step,y+(i//cols)*step,r,color)
def crab(f,x,y,s=1,color=TEAL):
    f.a.append(f'<g transform="translate({x} {y}) scale({s})">')
    f.path('M-28 -13 Q0 -27 28 -13 L28 14 Q0 25 -28 14 Z',PANEL,color,3)
    for sign in [-1,1]:
        for k in range(4):f.path(f'M{sign*24} {-8+k*7} L{sign*(43+k*2)} {-18+k*15} L{sign*(57+k)} {-10+k*15}',stroke=color)
        f.line(sign*18,-15,sign*31,-35,color,3);f.path(f'M{sign*31} -35 L{sign*20} -43 M{sign*31} -35 L{sign*39} -46',stroke=color,w=3)
        f.circle(sign*12,-17,3,color)
    f.a.append('</g>')
def star(f,x,y,r,color=GOLD):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5;z=r if i%2==0 else r*.37;pts.append((x+z*math.cos(a),y+z*math.sin(a)))
    f.path('M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+' Z',PANEL,color,3)
def shell(f,x,y,s=1,lip=False):
    f.a.append(f'<g transform="translate({x} {y}) scale({s})">')
    f.path('M-35 38 Q-45 5 -20 -13 L-9 -34 L4 -20 L19 -28 L23 -9 Q43 3 34 27 L13 55 Q2 39 -17 47 Z',PANEL,GOLD,3)
    f.path('M-21 17 Q-18 -6 6 -5 Q26 -1 18 17 Q10 31 -4 23 Q-12 16 -2 10',stroke=GOLD)
    if lip:f.path('M27 -4 Q61 -3 53 29 L19 55 Q40 30 27 -4 Z',TEAL,TEAL,3)
    f.a.append('</g>')
def gauge(f,x,y,w,value,color=TEAL):
    f.rect(x,y,w,19,GRID,rx=0);f.rect(x,y,w*value/100,19,color,rx=0)
def node(f,x,y,w,en,es,col=TEAL):
    f.rect(x,y,w,48,PANEL,col);label(f,x+w/2,y+20,en,es,14,col)

def build_panels():
    out={}
    def save(f,en,es):out[f's12-l{f.n:02}.html']=f.finish([en,es])
    f=Figure(1,'Skeletons without backbones','Esqueletos sin columna vertebral')
    crab(f,100,167,1.1)
    label(f,100,258,'Crab: external','Cangrejo: externo',15,TEAL)
    f.circle(283,165,48,'none',MUTED);f.circle(283,165,38,PANEL,GOLD)
    for i in range(12):
        a=i*math.pi/6;f.line(283+39*math.cos(a),165+39*math.sin(a),283+61*math.cos(a),165+61*math.sin(a),TEAL,2)
    label(f,283,258,'Urchin: internal','Erizo: interno',15,GOLD)
    f.line(285,197,318,224,GOLD);f.text(190,318,'Both / Ambos: no vertebrae / sin vértebras',14,anchor='middle')
    f.footer('A skeleton is not a backbone.','Un esqueleto no es columna vertebral.')
    save(f,'Schematic crab exoskeleton and sea-urchin endoskeleton (gold), with the outer body outline in gray. Spines project outward; neither animal has vertebrae. Anatomy not to scale.','Exoesqueleto de cangrejo y endoesqueleto de erizo esquemáticos (dorado), con contorno externo gris. Las espinas sobresalen; ninguno tiene vértebras. Sin escala anatómica.')

    f=Figure(2,'Symmetry changes with life stage','La simetría cambia con la etapa')
    f.path('M95 104 Q58 124 66 164 Q45 202 78 221 L95 192 L112 221 Q145 202 124 164 Q132 124 95 104 Z',PANEL,TEAL,3)
    f.line(95,90,95,240,GOLD,2,True);label(f,95,272,'Bilateral larva','Larva bilateral',15,TEAL)
    star(f,282,169,65)
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5;f.line(282,169,282+55*math.cos(a),169+55*math.sin(a),GOLD,1,True)
    label(f,282,272,'Five-part adult','Adulto de cinco partes',15,GOLD)
    f.footer('Sea-star example; stage matters.','Ejemplo de estrella; la etapa importa.')
    save(f,'Schematic bilateral larva and pentaradial adult sea star. These illustrate symmetry, not a detailed larval identification key or a rule for every adult echinoderm.','Larva bilateral y estrella adulta pentarradial esquemáticas. Ilustran simetría, no clave larval detallada ni regla para todo equinodermo adulto.')

    f=Figure(3,'Similar shells, different groups','Conchas semejantes, grupos distintos')
    f.path('M36 129 L48 92 L76 92 L89 129 Z',PANEL,TEAL,3);f.line(61,98,61,123,TEAL)
    label(f,235,105,'Barnacle → crustacean','Balano → crustáceo',16,TEAL)
    f.path('M35 201 Q35 151 89 177 Q90 213 35 201 Z',PANEL,GOLD,3);f.line(39,198,84,180,GOLD)
    label(f,235,178,'Clam → bivalve mollusk','Almeja → molusco bivalvo',15,GOLD)
    f.path('M39 294 Q27 264 42 249 L43 232 L56 232 L57 248 Q71 242 77 256 L82 237 L93 242 L86 268 Q85 299 39 294 Z',PANEL,BLUE,3)
    label(f,235,265,'Tunicate → chordate','Tunicado → cordado',16,BLUE)
    f.footer('Attached does not identify a phylum.','Estar fijo no identifica el filo.')
    save(f,'Selected animal groups drawn schematically. Barnacles are arthropod crustaceans; clams are bivalve mollusks; tunicates are invertebrate chordates.','Grupos seleccionados esquemáticos. Balanos: crustáceos artrópodos; almejas: moluscos bivalvos; tunicados: cordados invertebrados.')

    f=Figure(4,'A process rate needs time','Una tasa necesita tiempo')
    for k in range(3):
        x=45+k*113;f.rect(x,111,71,100,PANEL,BLUE)
        for j in range(4):f.rect(x+7,188-j*19,57,15,TEAL,rx=0)
        label(f,x+35,236,f'Hour {k+1}',f'Hora {k+1}',14)
    f.text(190,292,'12 L ÷ 3 h = 4 L/h',26,GOLD,anchor='middle')
    f.footer('Count ≠ filtration rate.','Conteo ≠ tasa de filtración.')
    save(f,'Hypothetical processed-water volumes: four one-liter blocks per hour for three hours. This illustrates volume/time, not a universal filtration rate for any species.','Volúmenes hipotéticos procesados: cuatro bloques de un litro por hora durante tres horas. Ilustra volumen/tiempo, no tasa universal de una especie.')

    f=Figure(5,'Follow a defined cohort','Sigue una cohorte definida')
    for i in range(100):f.circle(73+(i%10)*26,91+(i//10)*17,5,TEAL if i<40 else GRID)
    f.text(190,292,'40 ÷ 100 × 100 = 40%',24,GOLD,anchor='middle')
    f.text(190,321,'Surviving / Supervivientes',15,TEAL,anchor='middle')
    f.footer('Use the same starting cohort.','Usa la misma cohorte inicial.')
    save(f,'Hypothetical closed cohort of 100 animals with known fates at a stated follow-up: 40 survive. Each dot is one original individual; gray marks the other 60. No immigration or new recruits are counted.','Cohorte cerrada hipotética de 100 animales con destino conocido en un seguimiento definido: sobreviven 40. Cada punto es un individuo original; gris marca los otros 60. No se cuentan inmigrantes ni nuevos reclutas.')

    f=Figure(6,'Test the indirect links','Comprueba vínculos indirectos')
    node(f,77,82,226,'More grazing','Más pastoreo')
    arrow(f,190,134,190,165);f.text(271,155,'Hypothesis',12,GOLD);f.text(271,171,'Hipótesis',12,GOLD)
    node(f,77,174,226,'Less algae','Menos algas',BLUE)
    arrow(f,190,226,190,257);f.text(271,247,'Test / Probar',12,GOLD)
    node(f,55,266,270,'Recruitment response?','¿Respuesta de reclutamiento?',GOLD)
    f.footer('Measure every link and other pressures.','Mide vínculos y otras presiones.')
    save(f,'A proposed causal chain: grazing may reduce algae and thereby affect coral recruitment. Arrows are hypotheses requiring measurements, not proof that every reef responds this way.','Cadena causal propuesta: pastoreo puede reducir algas y afectar reclutamiento coralino. Flechas son hipótesis que requieren mediciones, no prueba de respuesta universal.')

    f=Figure(7,'Responses depend on stage','Respuestas dependen de la etapa')
    f.text(25,88,'Relative response / Respuesta relativa',14,TEAL)
    for val in [0,.5,1]:
        y=267-val*142;f.line(55,y,338,y,GRID,1);f.text(44,y+5,str(val),13,MUTED,anchor='end')
    xs=[62,195,329]
    for vals,col in [([.4,1,.5],TEAL),([.2,.6,.9],GOLD)]:
        pts=[(a,267-b*142) for a,b in zip(xs,vals)]
        for a,b in zip(pts,pts[1:]):f.line(*a,*b,col,3)
        for a,b in pts:f.circle(a,b,4,col)
    for xx,t in zip(xs,['Low / Bajo','Mid / Medio','High / Alto']):f.text(xx,292,t,12,anchor='middle')
    f.text(190,316,'Flow / Flujo',14,MUTED,anchor='middle');f.text(65,109,'Larva',13,TEAL);f.text(220,109,'Adult / Adulto',13,GOLD)
    f.footer('Invented curves; not species tolerances.','Curvas ficticias; no tolerancias reales.')
    save(f,'Toy dimensionless response index versus low, medium, and high flow. Different stage responses illustrate conditional effects of flow, food, oxygen, and exposure; these are not measured tolerance curves.','Índice ficticio adimensional frente a flujo bajo, medio y alto. Respuestas distintas ilustran efectos condicionados por flujo, alimento, oxígeno y exposición; no son curvas medidas de tolerancia.')

    f=Figure(8,'Divide count by sampled area','Divide conteo por área muestreada')
    f.rect(40,95,300,142,PANEL,TEAL)
    for i in range(12):f.circle(86+(i%4)*64,123+(i//4)*45,8,TEAL)
    f.rect(40,239,300,31,BG);f.text(190,259,'20 m² sampled / muestreados',17,TEAL,anchor='middle')
    f.text(190,310,'D = 12/20 = 0.6 animals/m²',22,GOLD,anchor='middle')
    f.footer('Observed density; detection can be imperfect.','Densidad observada; detección imperfecta.')
    save(f,'Hypothetical twelve animals observed in 20 m². The boundary defines sampled area; no correction for missed individuals is implied.','Doce animales hipotéticos observados en 20 m². El límite define el área; no implica corrección por individuos no detectados.')

    f=Figure(9,'Calibrate the image scale','Calibra la escala de imagen')
    shell(f,189,159,1.2)
    f.line(270,118,270,225,GOLD);f.line(262,118,278,118,GOLD);f.line(262,225,278,225,GOLD)
    f.line(178,118,259,118,GRID,1,True);f.line(205,225,259,225,GRID,1,True)
    f.text(190,263,'200 pixels / píxeles',17,GOLD,anchor='middle')
    f.text(190,299,'200 px × 0.02 cm/px = 4 cm',21,TEAL,anchor='middle')
    f.footer('Put the scale in the measurement plane.','Coloca la escala en el plano medido.')
    save(f,'Hypothetical calibrated image measurement. The indicated endpoints span 200 pixels at 0.02 cm per pixel; these are supplied image values, not actual screen-pixel dimensions or a species diagnostic.','Medición hipotética calibrada. Los extremos abarcan 200 píxeles a 0,02 cm por píxel; son valores suministrados, no píxeles reales de pantalla ni diagnóstico de especie.')

    f=Figure(10,'Define the belt area','Define el área de la banda')
    f.rect(55,159,250,20,PANEL,TEAL)
    for k in range(10):f.circle(68+k*24,169,3,GOLD)
    f.line(55,128,305,128,GOLD);f.line(55,120,55,137,GOLD);f.line(305,120,305,137,GOLD);f.text(180,110,'25 m',23,GOLD,anchor='middle')
    f.line(323,159,323,179,BLUE);f.line(315,159,331,159,BLUE);f.line(315,179,331,179,BLUE);f.text(340,150,'2 m',15,BLUE,anchor='middle')
    f.text(190,245,'Area / Área = 25 × 2',23,TEAL,anchor='middle');f.text(190,286,'= 50 m²',29,GOLD,anchor='middle')
    f.footer('Width and inclusion rules must be stated.','Define ancho y reglas de inclusión.')
    save(f,'Hypothetical 25 m by 2 m belt, drawn at the correct aspect ratio. Dots merely mark targets; the example does not prescribe a universal survey protocol.','Banda hipotética de 25 por 2 m, con proporciones correctas. Puntos solo marcan objetivos; el ejemplo no prescribe protocolo universal.')

    f=Figure(11,'Check completeness and zeros','Comprueba integridad y ceros')
    for i in range(20):
        xx=34+(i%10)*32;yy=102+(i//10)*44;f.rect(xx,yy,24,28,TEAL if i<18 else GRID,rx=2)
    f.text(190,213,'18/20 = 90% complete / completos',20,GOLD,anchor='middle')
    node(f,25,252,155,'0 detected','0 detectados',TEAL);node(f,200,252,155,'Not surveyed','Sin muestreo',MUTED)
    f.text(190,281,'≠',20,GOLD,anchor='middle')
    f.footer('Completeness does not prove accuracy.','La integridad no demuestra exactitud.')
    save(f,'Hypothetical 20 planned records, of which 18 are complete. Below, a completed zero-detection survey is distinguished from no survey; completeness and accuracy are separate qualities.','Veinte registros planeados hipotéticos, 18 completos. Abajo, cero detecciones en muestreo completo se distingue de ausencia de muestreo; integridad y exactitud son cualidades distintas.')

    f=Figure(12,'Two ways to describe cover change','Dos formas de describir cambio')
    f.bars([('Before','Antes',20,BLUE),('After','Después',30,TEAL)],maximum=100,y=94)
    f.text(190,269,'30% − 20% = +10 pp',23,GOLD,anchor='middle');f.text(190,308,'(30 − 20)/20 × 100 = +50%',21,GOLD,anchor='middle')
    f.footer('Percentage points ≠ relative percent.','Puntos porcentuales ≠ porcentaje relativo.')
    save(f,'Hypothetical cover increase. Bars share a zero-to-100% scale; the absolute change is ten percentage points and the relative increase is fifty percent.','Aumento hipotético de cobertura. Barras de cero a 100%; cambio absoluto de diez puntos porcentuales y aumento relativo de cincuenta por ciento.')

    f=Figure(13,'Map effort beside detections','Mapea esfuerzo junto a detecciones')
    data=[('9','20 m²'),('0','20 m²'),('—','0 m²'),('2','20 m²'),('—','0 m²'),('1','20 m²')]
    for i,(v,a) in enumerate(data):
        xx=25+(i%3)*114;yy=93+(i//3)*90;f.rect(xx,yy,103,78,PANEL if v!='—' else BG,GRID);f.text(xx+51,yy+32,v,26,TEAL if v!='—' else MUTED,anchor='middle');f.text(xx+51,yy+60,a,14,MUTED,anchor='middle')
    f.text(190,301,'Count / Conteo; area / área',15,anchor='middle')
    f.footer('Unvisited ≠ empty; high count ≠ source.','Sin visitar ≠ vacío; conteo alto ≠ fuente.')
    save(f,'Hypothetical map cells showing count and surveyed area. A dash marks no visit. Even the highest observed density does not establish reproduction and dispersal needed to identify a source.','Celdas hipotéticas con conteo y área. Raya indica sin visita. Ni la mayor densidad observada demuestra reproducción y dispersión necesarias para identificar una fuente.')

    f=Figure(14,'Visibility changes through the day','La visibilidad cambia durante el día')
    for xx,en,es,visible in [(25,'Day','Día',2),(205,'Night','Noche',5)]:
        f.rect(xx,99,150,153,PANEL,GRID);label(f,xx+75,126,en,es,17,TEAL)
        for i in range(6):f.circle(xx+35+(i%3)*40,184+(i//3)*38,10,TEAL if i<visible else GRID,MUTED if i>=visible else None)
        label(f,xx+75,282,f'{visible} seen','observados',17,GOLD)
    f.footer('Same six animals; different detections.','Mismos seis animales; distintas detecciones.')
    save(f,'Hypothetical fixed group of six animals. Bright dots are seen; dim dots are present but missed. The contrast illustrates detection, not measured day/night behavior or population growth.','Grupo fijo hipotético de seis animales. Puntos brillantes se observan; tenues están presentes sin detectar. Ilustra detección, no conducta diurna/nocturna medida ni crecimiento poblacional.')

    f=Figure(15,'Many images, one sampling plot','Muchas imágenes, una parcela')
    for i in range(10):
        xx=24+(i%5)*69;yy=90+(i//5)*70;f.rect(xx,yy,59,53,PANEL,GRID)
        for dx,dy in [(17,15),(38,32),(20,38)]:f.circle(xx+dx,yy+dy,4,TEAL)
        f.text(xx+30,yy+66,str(i+1),12,MUTED,anchor='middle')
    arrow(f,190,233,190,268,GOLD);f.rect(107,275,166,43,PANEL,TEAL);f.text(190,302,'Plot A / Parcela A',18,TEAL,anchor='middle')
    f.footer('10 photos of one plot ≠ 10 plots.','10 fotos de una parcela ≠ 10 parcelas.')
    save(f,'Ten hypothetical photographs show the same plot. Repeated scoring can assess measurement consistency, but it does not provide ten independent habitat replicates.','Diez fotos hipotéticas de la misma parcela. Repetir puntuaciones evalúa consistencia, pero no aporta diez réplicas independientes del hábitat.')

    f=Figure(16,'Weight habitats by their area','Pondera hábitats por su área')
    f.rect(20,95,85,64,TEAL,rx=0);f.rect(105,95,255,64,BLUE,rx=0)
    f.text(62,121,'A',21,BG,anchor='middle');f.text(62,146,'100 m²',14,BG,anchor='middle');f.text(232,121,'B',21,BG,anchor='middle');f.text(232,146,'300 m²',14,BG,anchor='middle')
    f.text(20,196,'A: 0.4 × 100 = 40 animals / animales',16,TEAL);f.text(20,226,'B: 0.1 × 300 = 30 animals / animales',16,BLUE)
    f.text(190,278,'D = (40 + 30)/(100 + 300)',22,GOLD,anchor='middle');f.text(190,314,'= 0.175 animals/m²',24,GOLD,anchor='middle')
    f.footer('Weights must match the target area.','Pesos deben corresponder al área objetivo.')
    save(f,'Hypothetical habitat strata drawn in their 1:3 area ratio. Area-wide density is 70/400 = 0.175 animals/m², assuming representative stratum estimates and valid habitat areas.','Estratos hipotéticos con proporción de áreas 1:3. Densidad del área: 70/400 = 0,175 animales/m², suponiendo estimaciones representativas y áreas válidas.')

    f=Figure(17,'Balance one population interval','Balance de un intervalo poblacional')
    f.table(['Term / Término','Animals / Animales'],[['Start / Inicio','50'],['New recruits / Reclutas','+12'],['Deaths / Muertes','−7']],widths=[20,255],y=96)
    f.text(190,285,'50 + 12 − 7 = 55',28,GOLD,anchor='middle')
    f.footer('Assume no immigration or emigration.','Supón sin inmigración ni emigración.')
    save(f,'Closed-population teaching model for one interval: 50 initial animals, 12 new recruits, and 7 deaths. Counting unit and stage remain consistent; this is not an observed abundance estimate.','Modelo didáctico cerrado de un intervalo: 50 animales iniciales, 12 nuevos reclutas y 7 muertes. Unidad y etapa son coherentes; no es abundancia observada.')

    f=Figure(18,'Separate effort from outcomes','Separa esfuerzo de resultados')
    for yy,title,es,n,col in [(100,'Placed: 100','Colocados: 100',100,BLUE),(185,'Surviving: 60','Supervivientes: 60',60,TEAL),(270,'New recruits: 12','Reclutas nuevos: 12',12,GOLD)]:
        label(f,190,yy,title,es,16,col)
        f.rect(30,yy+34,320,19,GRID,rx=0);f.rect(30,yy+34,320*n/100,19,col,rx=0)
    f.footer('Placement alone does not prove benefit.','Colocar no demuestra beneficio por sí solo.')
    save(f,'Hypothetical oyster-placement example. All bars share a zero-to-100-animal scale. The surviving originals and new recruits are distinct follow-up outcomes, not successive totals of one cohort.','Ejemplo hipotético de colocación de ostras. Barras de cero a 100 animales. Originales supervivientes y nuevos reclutas son resultados distintos, no totales sucesivos de una cohorte.')

    f=Figure(19,'Similar mortality, separate evidence','Mortalidad similar, pruebas distintas')
    f.text(190,93,'Diadema antillarum',21,TEAL,anchor='middle',italic=True)
    f.line(69,133,69,289,GRID,3)
    for yy,date,col in [(137,'1983–1984',BLUE),(231,'2022',TEAL),(303,'2023',GOLD)]:f.circle(69,yy,6,col);f.text(21,yy-16,date,16,col)
    label(f,245,142,'Earlier mortality','Mortalidad anterior',16,BLUE);f.text(245,182,'Cause unresolved / Causa sin resolver',13,MUTED,anchor='middle')
    label(f,245,229,'New mortality event','Nuevo evento de mortalidad',16,TEAL)
    label(f,245,303,'Ciliate evidence published','Pruebas de ciliado publicadas',14,GOLD)
    f.footer('Evidence for 2022 does not resolve 1983.','Pruebas de 2022 no resuelven 1983.')
    save(f,'Historical chronology, not a scaled time axis. Hewson and colleagues (2023) identified a scuticociliate cause for the investigated 2022 event; that evidence does not establish the cause of the 1983–1984 mortality.','Cronología histórica sin eje temporal a escala. Hewson y colaboradores (2023) identificaron un ciliado en el evento investigado de 2022; no establece la causa de la mortalidad de 1983–1984.')

    f=Figure(20,'Sample the habitat strata','Muestrea los estratos de hábitat')
    for xx,yy,en,es,col in [(25,89,'Reef','Arrecife',TEAL),(205,89,'Sediment','Sedimento',GOLD),(25,217,'Water column','Columna de agua',BLUE),(205,217,'Deep habitat','Hábitat profundo',MUTED)]:
        f.rect(xx,yy,150,111,PANEL,GRID);label(f,xx+75,yy+24,en,es,15,col)
        if en=='Reef':
            for k in range(3):f.path(f'M{xx+35+k*40} {yy+98} V{yy+60} M{xx+35+k*40} {yy+78} l-12 -12 M{xx+35+k*40} {yy+83} l12 -16',stroke=col,w=3)
        elif en=='Sediment':
            f.path(f'M{xx+10} {yy+70} Q{xx+70} {yy+51} {xx+140} {yy+69}',stroke=col)
            for k in range(14):f.circle(xx+16+(k%7)*20,yy+83+(k//7)*14,2,col)
        elif en=='Water column':
            for k in range(3):f.path(f'M{xx+13} {yy+62+k*16} Q{xx+45} {yy+52+k*16} {xx+75} {yy+62+k*16} T{xx+137} {yy+62+k*16}',stroke=col)
        else:
            for k in range(3):f.path(f'M{xx+40+k*37} {yy+100} V{yy+65} M{xx+40+k*37} {yy+77} l-11 -13 M{xx+40+k*37} {yy+84} l11 -15',stroke=col,w=2)
    f.footer('Reef-only sampling misses other habitats.','Muestrear solo arrecife omite otros hábitats.')
    save(f,'Schematic strata, not a geographic map or complete list of habitats. Different target groups and environments may require different methods and explicit coverage limits.','Estratos esquemáticos, no mapa geográfico ni lista completa. Grupos y ambientes distintos pueden requerir métodos distintos y límites de cobertura explícitos.')

    f=Figure(21,'Look beyond shell length','Mira más allá de longitud de concha')
    shell(f,94,166,1.15,False);shell(f,275,166,1.15,True)
    label(f,95,279,'Thin lip','Labio delgado',16,GOLD);label(f,278,279,'Developed lip','Labio desarrollado',16,TEAL)
    arrow(f,331,104,323,169,TEAL);f.text(273,92,'Lip / Labio',15,TEAL)
    f.text(190,324,'Queen conch / Caracol reina',16,MUTED,anchor='middle')
    f.footer('Length alone does not establish maturity.','La longitud sola no demuestra madurez.')
    save(f,'Schematic queen-conch shells emphasizing outer-lip development. Lip thickness and other species-appropriate evidence matter; the drawing supplies neither a legal harvest threshold nor an age or maturity diagnosis.','Conchas esquemáticas de caracol reina destacando labio externo. Importan su espesor y otras pruebas pertinentes; el dibujo no da límite legal de captura ni diagnóstico de edad o madurez.')

    f=Figure(22,'Borders and biology differ','Fronteras y biología difieren')
    f.line(190,83,190,315,MUTED,2,True);label(f,88,108,'Unit A','Unidad A',16,TEAL);label(f,287,108,'Unit B','Unidad B',16,BLUE)
    f.rect(33,242,113,43,PANEL,TEAL);f.rect(235,242,113,43,PANEL,BLUE);label(f,89,258,'Adults','Adultos',14,TEAL);label(f,291,258,'Adults','Adultos',14,BLUE)
    f.path('M90 235 Q85 145 180 153 Q275 140 289 231',stroke=GOLD,w=2);arrow(f,286,220,289,231,GOLD)
    for xx,yy in [(110,179),(150,158),(209,157),(252,177)]:f.circle(xx,yy,4,GOLD)
    label(f,190,205,'Potential larval route','Posible ruta larval',14,GOLD)
    f.footer('A drawn connection is a hypothesis.','Una conexión dibujada es una hipótesis.')
    save(f,'Two hypothetical management units with attached adults and a possible cross-boundary larval route. Actual connectivity requires biological and circulation evidence; boundaries do not themselves establish isolation or exchange.','Dos unidades hipotéticas con adultos fijos y posible ruta larval transfronteriza. La conectividad real requiere pruebas biológicas y de circulación; los límites no demuestran aislamiento ni intercambio.')

    f=Figure(23,'Repeat visits to study detection','Repite visitas para estudiar detección')
    f.table(['Site / Sitio','Visits / Visitas 1  2  3'],[['A','1   0   1'],['B','0   0   0'],['C','0   1   1']],widths=[20,186],y=99)
    f.text(190,274,'Sites detected / Sitios detectados: 2/3',17,GOLD,anchor='middle')
    f.text(190,305,'1 = detected / detectado',14,MUTED,anchor='middle');f.text(190,326,'0 = no detection / sin detección',14,MUTED,anchor='middle')
    f.footer('All zeros do not prove absence.','Todos ceros no demuestran ausencia.')
    save(f,'Hypothetical detection histories. Two of three sites had detections, but that naive detected-site fraction is not a detection-corrected occupancy estimate. Repeat-visit models require appropriate assumptions.','Historias hipotéticas de detección. Dos de tres sitios tuvieron detecciones, pero esa fracción no estima ocupación corregida por detección. Modelos de visitas repetidas requieren supuestos adecuados.')

    f=Figure(24,'Richness is not a health score','Riqueza no es puntuación de salud')
    for yy,name,labels in [(112,'Site A / Sitio A',['A','B','C']),(228,'Site B / Sitio B',['A','B','C','X'])]:
        f.text(20,yy,name,16,TEAL)
        for i,t in enumerate(labels):
            col=RED if t=='X' else TEAL;f.circle(59+i*78,yy+42,23,PANEL,col);f.text(59+i*78,yy+48,t,21,col,anchor='middle')
    f.text(190,314,'X: introduced / introducida',15,RED,anchor='middle')
    f.footer('4 species ≠ automatically healthier than 3.','4 especies ≠ más salud automática que 3.')
    save(f,'Hypothetical species lists under matched search effort. Site B has an extra introduced species; richness alone cannot rank ecosystem condition or establish that the introduction caused harm.','Listas hipotéticas con esfuerzo comparable. B tiene una especie introducida adicional; la riqueza sola no clasifica condición ni demuestra daño causado por la introducción.')

    f=Figure(25,'Acidification means a pH decrease','Acidificación significa bajar pH')
    f.text(88,116,'8.1',40,TEAL,anchor='middle');arrow(f,141,101,234,101,GOLD);f.text(292,116,'8.0',40,BLUE,anchor='middle')
    label(f,88,145,'Before','Antes',15,TEAL);label(f,292,145,'After','Después',15,BLUE)
    f.line(45,248,335,248,MUTED,2)
    for v in [7,7.5,8,8.5]:
        xx=45+(v-7)/1.5*290;f.line(xx,240,xx,256,MUTED);f.text(xx,280,str(v),14,MUTED,anchor='middle')
    a=45+1.1/1.5*290;b=45+1/1.5*290;f.circle(a,248,5,TEAL);f.circle(b,248,5,BLUE);arrow(f,a,219,b,219,GOLD)
    f.text(190,317,'Both / Ambos: pH > 7',22,GOLD,anchor='middle')
    f.footer('Lower pH need not fall below seven.','Un pH menor no necesita bajar de siete.')
    save(f,'Hypothetical pH decrease measured on the same scale: 8.1 to 8.0. Acidification describes the direction of change; it does not require pH below seven or imply immediate shell dissolution.','Descenso hipotético en la misma escala: 8,1 a 8,0. Acidificación describe dirección del cambio; no requiere pH menor de siete ni implica disolución inmediata de conchas.')

    f=Figure(26,'Oxygen has sources and losses','Oxígeno tiene aportes y pérdidas')
    node(f,25,80,330,'Nutrients → organic production','Nutrientes → producción orgánica',TEAL)
    arrow(f,190,131,190,161,TEAL)
    node(f,25,166,330,'Decomposition consumes oxygen','Descomposición consume oxígeno',GOLD)
    arrow(f,190,218,190,259,GOLD);f.text(205,243,'− O₂',17,GOLD)
    f.rect(114,266,152,49,PANEL,BLUE);label(f,190,287,'Water O₂','O₂ del agua',16,BLUE)
    arrow(f,37,290,106,290,TEAL);f.text(43,259,'Mixing',13,TEAL);f.text(43,276,'Mezcla',12,TEAL);f.text(72,313,'+ O₂',15,TEAL)
    f.footer('Net change depends on both sides.','Cambio neto depende de ambos lados.')
    save(f,'Conceptual oxygen balance. Nutrient-supported organic matter may fuel oxygen consumption; mixing with oxygenated water can supply oxygen. Actual response also depends on light, respiration, circulation, and timing.','Balance conceptual. Materia orgánica favorecida por nutrientes puede consumir oxígeno; mezclar con agua oxigenada puede aportarlo. Respuesta depende también de luz, respiración, circulación y fechas.')

    f=Figure(27,'Find the life-stage bottleneck','Encuentra la etapa limitante')
    rows=[('Larvae / Larvas',100,TEAL),('Juveniles',10,GOLD),('Adults / Adultos',8,BLUE)]
    for i,(lab,n,col) in enumerate(rows):
        yy=101+i*74;f.text(20,yy,lab,16,col);f.rect(20,yy+12,280*n/100,22,col,rx=0);f.text(321,yy+30,str(n),20,col,anchor='middle')
    f.text(190,321,'100 → 10: 10%     10 → 8: 80%',20,GOLD,anchor='middle')
    f.footer('Protecting adults may miss earlier losses.','Proteger adultos puede omitir pérdidas previas.')
    save(f,'Hypothetical tracked cohort: 100 larvae, ten juveniles, and eight adults. Bars share a zero-to-100 scale. Transition survival highlights an early bottleneck, not species-specific survival rates.','Cohorte hipotética seguida: 100 larvas, diez juveniles y ocho adultos. Barras de cero a 100. Supervivencia entre etapas destaca limitación temprana, no tasas reales de una especie.')

    f=Figure(28,'Measure several recovery outcomes','Mide varios resultados de recuperación')
    label(f,190,96,'Cohort survival: 60/100','Supervivencia: 60/100',15,TEAL);gauge(f,30,126,270,60,TEAL);f.text(315,143,'60%',17,TEAL)
    label(f,190,183,'Habitat cover','Cobertura de hábitat',15,BLUE);gauge(f,30,213,270,30,BLUE);f.text(315,230,'30%',17,BLUE)
    label(f,190,274,'New recruits: 12 in 20 m²','Nuevos reclutas: 12 en 20 m²',15,GOLD);f.text(190,318,'12/20 = 0.6 recruits/m²',23,GOLD,anchor='middle')
    f.footer('One snapshot does not prove recovery.','Una instantánea no demuestra recuperación.')
    save(f,'Hypothetical follow-up measures: tracked-cohort survival, habitat cover, and recruit density. Percentage bars share zero-to-100% scales; different metrics require their own baselines and repeated follow-up.','Medidas hipotéticas: supervivencia de cohorte, cobertura y densidad de reclutas. Barras de cero a 100%; métricas distintas requieren sus líneas base y seguimiento repetido.')

    f=Figure(29,'Match the measure to the group','Ajusta la medida al grupo')
    f.rect(30,101,132,111,PANEL,TEAL)
    for i in range(10):f.circle(49+(i%5)*23,131+(i//5)*42,6,TEAL)
    crab(f,281,152,.75,GOLD);f.path('M222 213 Q245 199 266 215 T338 211',stroke=GOLD)
    label(f,96,246,'Attached barnacles','Balanos fijos',14,TEAL);label(f,282,246,'Mobile crabs','Cangrejos móviles',14,GOLD)
    f.text(95,302,'10/2 = 5/m²',20,TEAL,anchor='middle');f.text(283,302,'10/0.5 = 20/h',20,GOLD,anchor='middle')
    f.footer('Area density ≠ timed encounter rate.','Densidad por área ≠ tasa de encuentro.')
    save(f,'Two hypothetical surveys: ten barnacles in 2 m² and ten crab encounters during 0.5 hours. The measures have different denominators; the schematic crab is an icon, not the encounter count.','Dos muestreos hipotéticos: diez balanos en 2 m² y diez encuentros de cangrejos en 0,5 horas. Denominadores distintos; el cangrejo es icono, no número de encuentros.')

    f=Figure(30,'DNA signals need interpretation','Señales de ADN requieren interpretación')
    dots(f,40,114,12,cols=4,r=5,step=19);arrow(f,115,136,235,136,GOLD);f.circle(172,136,5,GOLD);dots(f,270,114,12,cols=4,r=5,step=19,color=GRID);f.circle(270,114,5,GOLD)
    label(f,190,188,'Gene flow ≠ rapid replenishment','Flujo génico ≠ reposición rápida',14,GOLD)
    f.line(20,218,360,218,GRID)
    f.path('M54 246 H93 L102 300 Q80 315 45 300 Z',PANEL,BLUE,2)
    for xx,yy in [(63,273),(84,286),(72,298)]:f.circle(xx,yy,3,BLUE)
    arrow(f,117,280,145,280,BLUE);f.text(250,279,'DNA + / ADN +',22,BLUE,anchor='middle');f.text(250,309,'Live adult? / ¿Adulto vivo?',15,MUTED,anchor='middle')
    f.footer('A genetic signal is not a population count.','Señal genética no es conteo poblacional.')
    save(f,'Conceptual distinctions. A few successful migrants can affect genetic exchange without rapidly restoring abundance. Environmental DNA can persist or move; a positive sample does not establish a live local adult or life stage.','Distinciones conceptuales. Pocos migrantes exitosos pueden afectar intercambio genético sin reponer rápidamente abundancia. ADNa persiste o se transporta; una muestra positiva no demuestra adulto vivo local ni etapa.')

    f=Figure(31,'Share records and their context','Comparte registros y su contexto')
    for xx,name,n,area in [(25,'A',4,2),(205,'B',6,3)]:
        f.rect(xx,93,150,103,PANEL,TEAL);dots(f,xx+32,122,n,cols=3,r=7,step=40);f.text(xx+75,221,f'{name}: {n} / {area} m²',19,GOLD,anchor='middle')
    arrow(f,102,239,168,274,TEAL);arrow(f,280,239,213,274,TEAL)
    f.rect(75,281,230,45,PANEL,TEAL);label(f,190,300,'Methods + IDs + questions','Métodos + ID + preguntas',14,TEAL)
    f.footer('Shared units do not make sites identical.','Unidades comunes no igualan los sitios.')
    save(f,'Fictional classroom records from two local sites. Both calculate two observed animals/m², but comparisons still require target identity, habitat, timing, method, effort, and uncertainty. Sharing questions is as important as sharing counts.','Registros escolares ficticios de dos sitios. Ambos dan dos animales observados/m², pero comparar requiere identidad, hábitat, fechas, método, esfuerzo e incertidumbre. Compartir preguntas importa tanto como conteos.')

    f=Figure(32,'Compare conditional scenarios','Compara escenarios condicionales')
    f.text(20,89,'Index / Índice; initial / inicial = 100',14,MUTED)
    for v in [80,100,120]:
        yy=278-(v-75)/50*155;f.line(50,yy,335,yy,GRID,1);f.text(42,yy+5,str(v),13,MUTED,anchor='end')
    xx=[57,194,331]
    for vals,col in [([100,110,121],TEAL),([100,90,81],BLUE)]:
        pts=[(z,278-(v-75)/50*155) for z,v in zip(xx,vals)]
        for a,b in zip(pts,pts[1:]):f.line(*a,*b,col,3)
        for z,y in pts:f.circle(z,y,4,col)
    f.text(190,109,'Annual rates / Tasas anuales',13,MUTED,anchor='middle');f.text(287,137,'+10%',14,TEAL);f.text(287,293,'−10%',14,BLUE)
    for z,yr in zip(xx,['0','1','2']):f.text(z,315,yr,14,MUTED,anchor='middle')
    f.text(194,333,'Year / Año',13,MUTED,anchor='middle')
    f.footer('Assumed rates; check against new records.','Tasas supuestas; contrasta nuevos registros.')
    save(f,'Conditional teaching scenarios: 100×1.1^t and 100×0.9^t give 121 and 81 after two years. Vertical axis is restricted to 75–125. Neither line is an observed record or a forecast for a real population.','Escenarios didácticos condicionales: 100×1,1^t y 100×0,9^t dan 121 y 81 en dos años. Eje vertical limitado a 75–125. Ninguna línea es observación ni pronóstico de población real.')
    assert len(out)==32
    return out

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    target=root/'content/learn-header-visuals-12.json'
    target.write_text(json.dumps({'section':12,'panels':build_panels()},ensure_ascii=False,indent=2)+'\n')
    print('Wrote 32 Section 12 teaching panels')
