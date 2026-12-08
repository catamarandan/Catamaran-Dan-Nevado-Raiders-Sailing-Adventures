"""Original bilingual instructional diagrams for Fish Population Surveys.
All numeric examples and maps are hypothetical, not expedition observations.
"""
from section16_visuals import Figure,BG,INK,TEAL,GOLD,MUTED,RED,BLUE,GRID
from math import pi

def fishes(f,n,x=35,y=95,cols=5,dx=65,dy=45,color=TEAL,w=42):
    for i in range(n):f.fish(x+i%cols*dx,y+i//cols*dy,w,w*0.36,color)
def rule(f,x1,x2,y,label,color=GOLD):
    f.line(x1,y,x2,y,color);f.line(x1,y-5,x1,y+5,color);f.line(x2,y-5,x2,y+5,color)
    f.text((x1+x2)/2,y-10,label,14,color,anchor='middle')
def formula(f,lines,y=115):
    for text,size,col in lines:f.text(190,y,text,size,col,anchor='middle');y+=48

def build_panels():
    out={}
    def save(f,en,es):out[f's19-l{f.n:02}.html']=f.finish([en,es])
    f=Figure(1,'Ten fish, three species','Diez peces, tres especies')
    for y,label,n,col in [(106,'A',5,TEAL),(178,'B',3,BLUE),(250,'C',2,GOLD)]:
        f.text(20,y+15,label,19,col);fishes(f,n,x=60,y=y,dx=57,w=41,color=col);f.text(345,y+15,str(n),20,col)
    f.text(190,315,'5 + 3 + 2 = 10',25,GOLD,anchor='middle')
    f.footer('Abundance: 10; richness: 3 species.','Abundancia: 10; riqueza: 3 especies.')
    save(f,'Ten invented fish symbols, with letters and colors distinguishing three species. Counts describe this example only.','Diez símbolos inventados; letras y colores distinguen tres especies. Conteos solo del ejemplo.')

    f=Figure(2,'Choose sites before counting','Elige sitios antes de contar')
    for row in range(4):
        for col in range(6):f.rect(40+col*50,90+row*50,47,47,'#246c65' if col<2 else '#514f43',GRID,0)
    for col,row in [(0,1),(2,0),(3,3),(4,1),(5,2)]:f.circle(63+col*50,113+row*50,14,'none',GOLD)
    f.text(190,317,'Selected cells / Celdas elegidas',16,GOLD,anchor='middle')
    f.footer('Keep valid low-count sites in the sample.','Conserva sitios válidos con pocos peces.')
    save(f,'Fictional habitat grid. Gold circles indicate preselected cells; cell colors denote different habitat patches, not fish abundance.','Cuadrícula ficticia. Círculos dorados indican selección previa; colores de celdas son hábitats, no abundancia.')

    f=Figure(3,'Keep the sampling hierarchy','Conserva la jerarquía de muestreo')
    for i in range(2):
        x=25+i*183;f.rect(x,92,147,190,'#103c4b',GRID);f.text(x+73,121,'Site / Sitio '+str(i+1),16,TEAL,anchor='middle')
        for j in range(3):
            y=154+j*44;f.line(x+15,y,x+130,y,BLUE,3);f.text(x+73,y-8,'T'+str(j+1),13,MUTED,anchor='middle')
    f.text(190,319,'2 × 3 = 6 transects / transectos',20,GOLD,anchor='middle')
    f.footer('Six transects still represent two sites.','Seis transectos representan dos sitios.')
    save(f,'Nested hypothetical sampling design. T denotes a transect; this figure does not establish independence among nearby transects.','Diseño anidado hipotético. T es transecto; el dibujo no establece independencia entre transectos cercanos.')

    f=Figure(4,'Account for arrivals and departures','Cuenta llegadas y salidas')
    f.table(['Component / Componente','Fish / Peces'],[['Start / Inicio','100'],['Births / Nacimientos','+20'],['Arrivals / Llegadas','+10'],['Deaths / Muertes','−15'],['Departures / Salidas','−5']],widths=[20,280],y=88)
    f.text(190,325,'Next / Siguiente = 110',24,GOLD,anchor='middle')
    f.footer('A complete model, not a single count.','Modelo completo, no conteo aislado.')
    save(f,'Hypothetical population accounting for a fixed area and interval; each component counts individuals.','Contabilidad poblacional hipotética de área e intervalo fijos; cada componente cuenta individuos.')

    f=Figure(5,'Counts differ; densities match','Conteos distintos; igual densidad')
    for x,label,count,area in [(25,'A',20,100),(208,'B',40,200)]:
        f.rect(x,102,147,173,'#103c4b',GRID);f.text(x+73,132,label,24,TEAL,anchor='middle');f.text(x+73,170,str(count)+' fish / peces',17,anchor='middle');f.text(x+73,208,str(area)+' m²',23,BLUE,anchor='middle');f.text(x+73,249,'n / A = 0.2',19,GOLD,anchor='middle')
    f.text(190,319,'0.2 fish/m² / peces/m²',23,GOLD,anchor='middle')
    f.footer('State the area, not just the fish count.','Indica el área además del conteo.')
    save(f,'Two hypothetical surveys. Cards compare values and are not drawings of the sampled areas to scale.','Dos censos hipotéticos. Tarjetas comparan valores; no dibujan áreas a escala.')

    f=Figure(6,'Detection changes expected counts','Detección cambia conteos esperados')
    f.text(190,94,'N = 20 present / presentes',20,TEAL,anchor='middle')
    f.bars([('p = 0.8','p = 0,8',16,TEAL),('p = 0.4','p = 0,4',8,BLUE)],maximum=20,y=133,unit='')
    f.text(190,302,'Expected / Esperado = N × p',19,GOLD,anchor='middle')
    f.footer('Same N; different detection probability.','Misma N; distinta probabilidad de detección.')
    save(f,'Model expectations on a zero-to-20 count scale. Probabilities are fictional and outcomes need not equal expected counts.','Esperanzas de modelo en escala de cero a 20. Probabilidades ficticias; conteos reales pueden diferir.')

    f=Figure(7,'Hidden does not mean absent','Oculto no significa ausente')
    for i,label in enumerate(['Clear / Claro','Obscured / Obstruido']):
        y=106+i*116;f.text(20,y-14,label,16,TEAL);f.rect(20,y,340,78,'#103c4b',GRID)
        fishes(f,10,x=36,y=y+12,cols=5,dx=65,dy=31,w=37)
        if i:f.rect(21,y+40,338,37,GRID,rx=0);f.text(190,y+65,'5 hidden / ocultos',15,MUTED,anchor='middle')
    f.footer('10 present in both; 10 versus 5 visible.','10 presentes en ambos; 10 frente a 5 visibles.')
    save(f,'Controlled paper-model illustration: the second scene hides five of the same ten fish, without removing them.','Modelo controlado de papel: segunda escena oculta cinco de los mismos diez peces sin retirarlos.')

    f=Figure(8,'Use the correct length endpoints','Usa extremos de longitud correctos')
    f.path('M40 147 Q115 90 230 123 L260 135 L345 101 L320 147 L345 193 L260 159 L230 171 Q115 205 40 147 Z','#246c65',TEAL,2)
    f.circle(67,140,5,BG);f.path('M117 112 L165 78 L202 115',TEAL,TEAL)
    f.line(260,135,260,159,INK,2)
    for x in [40,260,320,345]:f.line(x,200,x,323,GRID,1,True)
    rule(f,40,260,238,'SL: standard / estándar',TEAL)
    rule(f,40,320,278,'FL: fork / furcal',BLUE)
    rule(f,40,345,319,'TL: total / total',GOLD)
    f.footer('Length convention must match the model.','La convención debe coincidir con el modelo.')
    save(f,'Schematic fork-tailed fish showing snout, caudal-fin base, fork, and longest tail extent. Follow the protocol’s posture and tail convention; not to scale.','Pez bifurcado esquemático: hocico, base caudal, horquilla y extremo. Sigue postura y convención del protocolo; sin escala.')

    f=Figure(9,'Two calibrated views of one target','Dos vistas calibradas del objetivo')
    f.fish(143,107,95,35,GOLD)
    for x in [50,265]:
        f.rect(x,252,64,42,'#103c4b',BLUE);f.circle(x+32,272,12,'none',BLUE);f.line(x+32,249,185,150,BLUE,2)
    rule(f,82,297,323,'Known baseline / Base conocida',TEAL)
    f.rect(63,194,254,23,BG,rx=0);f.text(190,211,'Matched target / Mismo objetivo',15,GOLD,anchor='middle')
    f.footer('Two pictures alone do not give a length.','Dos fotos solas no proporcionan longitud.')
    save(f,'Conceptual stereo geometry, not a calibration procedure or equipment specification. Cameras observe the same target from different positions.','Geometría estéreo conceptual, no procedimiento ni especificación. Cámaras observan mismo objetivo desde posiciones distintas.')

    f=Figure(10,'Total width defines the belt area','Anchura total define el área')
    f.rect(35,158,300,48,'#103c4b',TEAL,0);f.line(35,182,335,182,GOLD,1,True)
    rule(f,35,335,135,'25 m',TEAL)
    f.line(345,158,345,206,BLUE);f.line(340,158,350,158,BLUE);f.line(340,206,350,206,BLUE)
    f.text(190,241,'4 m total = 2 m + 2 m',20,BLUE,anchor='middle')
    f.text(190,299,'25 × 4 = 100 m²',27,GOLD,anchor='middle')
    f.footer('Width is both sides combined.','Anchura es la suma de ambos lados.')
    save(f,'Plan-view teaching belt with proportional 25:4 dimensions. Dashed line is the centerline; this is not a universal field protocol.','Banda didáctica en planta proporcionada 25:4. Línea discontinua es eje; no protocolo universal.')

    f=Figure(11,'Separate zero, missing and unknown','Separa cero, faltante y desconocido')
    for i,(value,en,es,col) in enumerate([('0','Valid search; none seen','Búsqueda válida; ninguno',TEAL),('—','No survey','Sin censo',MUTED),('?','Fish identity unresolved','Identidad del pez sin resolver',GOLD)]):
        y=94+i*78;f.rect(20,y,340,66,'#103c4b',GRID);f.text(47,y+43,value,30,col,anchor='middle');f.text(85,y+26,en,15,col);f.text(85,y+49,es,13,MUTED)
    f.footer('These records have different meanings.','Estos registros significan cosas distintas.')
    save(f,'Three hypothetical record states. An unidentified fish is neither a confirmed target-species record nor proof of absence.','Tres estados hipotéticos. Un pez no identificado no confirma especie objetivo ni prueba ausencia.')

    f=Figure(12,'Choose the intended average','Elige el promedio previsto')
    f.table(['Survey / Censo','n','Area / Área'],[['A','10','50 m²'],['B','30','100 m²']],widths=[20,190,260],y=90)
    f.text(190,227,'Pooled / Área combinada',18,TEAL,anchor='middle')
    f.text(190,256,'40/150 ≈ 0.267 fish/m²',22,GOLD,anchor='middle')
    f.text(190,292,'Equal weights / Pesos iguales',16,BLUE,anchor='middle')
    f.text(190,322,'(0.2 + 0.3)/2 = 0.25',22,BLUE,anchor='middle')
    f.footer('Different weights answer different questions.','Pesos distintos responden preguntas distintas.')
    save(f,'Hypothetical densities in fish/m². Pooling area and giving sites equal weight summarize different targets when areas differ.','Densidades hipotéticas en peces/m². Combinar áreas y dar igual peso a sitios resume objetivos distintos.')

    f=Figure(13,'Weight densities by habitat area','Pondera densidades por área')
    f.rect(20,96,85,47,TEAL,rx=0);f.rect(105,96,255,47,GOLD,rx=0)
    f.text(62,126,'25%',18,BG,anchor='middle');f.text(232,126,'75%',18,BG,anchor='middle')
    f.text(20,178,'Reef / Arrecife: 0.4 fish/m²',17,TEAL)
    f.text(20,211,'Sand / Arena: 0.1 fish/m²',17,GOLD)
    f.text(190,267,'0.25 × 0.4 + 0.75 × 0.1',22,anchor='middle')
    f.text(190,311,'= 0.175 fish/m²',27,GOLD,anchor='middle')
    f.footer('Weights describe area, not sample count.','Pesos describen área, no cantidad de muestras.')
    save(f,'Hypothetical habitat fractions and within-habitat mean densities. The strip shows area shares, not fish numbers.','Fracciones de hábitat y densidades medias hipotéticas. Franja muestra áreas, no números de peces.')

    f=Figure(14,'Compare the same seasonal window','Compara la misma época del año')
    f.text(20,89,'Fish / Peces per / por 100 m²',14,MUTED)
    for v in [0,5,10,15,20]:
        y=280-v*8;f.line(55,y,345,y,GRID,1);f.text(45,y+4,str(v),12,MUTED,anchor='end')
    points=[]
    for i,v in enumerate([10,12,15]):
        x=75+i*120;y=280-v*8;points.append((x,y));f.circle(x,y,5,TEAL);f.text(x,y-12,str(v),17,GOLD,anchor='middle');f.text(x,303,str(i+1),14,anchor='middle')
    for a,b in zip(points,points[1:]):f.line(*a,*b,TEAL,2)
    f.text(190,328,'Year / Año (April / Abril)',14,MUTED,anchor='middle')
    f.footer('10 → 15: +5 fish per 100 m²; +50%.','10 → 15: +5 peces por 100 m²; +50%.')
    save(f,'Hypothetical annual means. Lines connect survey occasions; no continuous measurements or causal effect are claimed.','Medias anuales hipotéticas. Líneas unen censos; no representan medición continua ni efecto causal.')

    f=Figure(15,'Same mean, different patchiness','Igual media, distinta heterogeneidad')
    f.text(20,90,'Count / Conteo (equal area / igual área)',13,MUTED)
    for y,label,values in [(158,'A',[10,10,10]),(242,'B',[0,0,30])]:
        f.text(20,y+5,label,20,GOLD);f.line(65,y,340,y,GRID)
        seen={}
        for v in values:
            offset=seen.get(v,0)*17;seen[v]=seen.get(v,0)+1;f.circle(65+v*9,y-offset,6,TEAL)
    for v in [0,10,20,30]:f.text(65+v*9,278,str(v),13,MUTED,anchor='middle')
    f.text(190,316,'Both means / Ambas medias = 10',19,GOLD,anchor='middle')
    f.footer('Ranges: A = 0; B = 30 fish.','Rangos: A = 0; B = 30 peces.')
    save(f,'Hypothetical equal-area transect counts. Stacked dots indicate repeated observations at the same count, not greater counts.','Conteos hipotéticos de igual área. Puntos apilados son observaciones repetidas del mismo valor, no conteos mayores.')

    f=Figure(16,'Frames are nested inside sites','Fotogramas anidados en sitios')
    for i in range(3):
        x=20+i*117;f.rect(x,94,106,182,'#103c4b',GRID);f.text(x+53,119,'Site / Sitio',13,TEAL,anchor='middle');f.text(x+53,144,str(i+1),19,TEAL,anchor='middle')
        for j in range(2):
            y=171+j*49;f.line(x+12,y+19,x+94,y+19,GRID)
            for k in range(4):f.rect(x+12+k*21,y,16,18,BLUE,rx=1)
    f.text(190,314,'3 × 2 × 4 = 24 frames',23,GOLD,anchor='middle')
    f.footer('24 frames; six transects; three sites.','24 fotogramas; seis transectos; tres sitios.')
    save(f,'Hypothetical hierarchy: each row is a transect and each rectangle a selected video frame. Frames are not independent site replicates.','Jerarquía hipotética: fila es transecto y rectángulo fotograma. Fotogramas no son réplicas independientes de sitios.')

    f=Figure(17,'Length and mass scale differently','Longitud y masa escalan distinto')
    f.text(190,99,'W = 0.01 L³',29,TEAL,anchor='middle')
    f.text(190,128,'W: g; L: cm — teaching model',14,MUTED,anchor='middle')
    f.text(190,149,'modelo didáctico',14,MUTED,anchor='middle')
    f.fish(35,183,110,40,BLUE);f.fish(35,258,220,80,TEAL)
    f.text(175,204,'10 cm → 10 g',20,BLUE);f.text(268,275,'20 cm',18,TEAL);f.text(268,302,'80 g',22,GOLD)
    f.footer('Double length → eight times the mass.','Doble longitud → ocho veces la masa.')
    save(f,'Invented cubic relationship, not coefficients for a real species. Fish lengths are drawn in a 1:2 ratio; mass is given by the equation.','Relación cúbica inventada, no coeficientes de especie real. Longitudes en razón 1:2; masa dada por ecuación.')

    f=Figure(18,'Convert sample biomass correctly','Convierte biomasa correctamente')
    f.table(['Group / Grupo','Mass / Masa'],[['3 × 80 g','240 g'],['2 × 10 g','20 g'],['Total in / en 100 m²','260 g']],widths=[20,275],y=88)
    f.text(190,257,'260/100 = 2.6 g/m²',23,TEAL,anchor='middle')
    f.text(190,307,'2.6 × 10 = 26 kg/ha',25,GOLD,anchor='middle')
    f.footer('1 ha = 10,000 m²; 1 kg = 1,000 g.','1 ha = 10 000 m²; 1 kg = 1000 g.')
    save(f,'Hypothetical model-based sample biomass. The factor ten converts g/m² to kg/ha; no real catch was weighed.','Biomasa muestral hipotética modelada. Factor diez convierte g/m² a kg/ha; no se pesó captura real.')

    f=Figure(19,'MaxN is the largest single count','MaxN es el mayor conteo simultáneo')
    for i,n in enumerate([2,5,3]):
        y=92+i*70;f.rect(20,y,340,60,'#103c4b',TEAL if n==5 else GRID);f.text(35,y+24,str(i+1),15,MUTED);fishes(f,n,x=70,y=y+19,cols=5,dx=49,w=35,color=GOLD if n==5 else BLUE)
    f.text(190,324,'max(2, 5, 3) = 5',27,GOLD,anchor='middle')
    f.footer('Do not add repeated frame appearances.','No sumes apariciones repetidas.')
    save(f,'Three fictional frames for one species. MaxN is five; unique individuals over the whole recording are not established by these counts.','Tres fotogramas ficticios de una especie. MaxN es cinco; conteos no establecen individuos únicos de toda grabación.')

    f=Figure(20,'Similar areas, different methods','Áreas similares, métodos distintos')
    f.rect(90,118,200,40,'#103c4b',TEAL,0);rule(f,90,290,99,'20 m × 4 m',TEAL)
    f.text(190,185,'Belt / Banda = 80 m²',19,TEAL,anchor='middle')
    f.circle(112,263,50,'#103c4b',BLUE);f.line(112,263,162,263,GOLD);f.text(123,252,'5 m',14,GOLD)
    f.text(224,250,'Circle / Círculo',15,BLUE,anchor='middle');f.text(246,282,'π × 5² ≈ 78.5 m²',18,GOLD,anchor='middle')
    f.footer('Area alone does not equate protocols.','Solo el área no iguala protocolos.')
    save(f,'Hypothetical footprints drawn at the same 10 pixels per meter scale. These dimensions are not a prescribed NOAA protocol.','Huellas hipotéticas a igual escala de 10 píxeles por metro. Dimensiones no prescritas por protocolo NOAA.')

    f=Figure(21,'Different sizes in different habitats','Distintos tamaños según hábitat')
    f.rect(20,104,155,165,'#103c4b',GRID);f.rect(205,104,155,165,'#103c4b',GRID)
    for x in [35,64,93,122,151]:f.path(f'M{x} 257 Q{x-14} 222 {x-10} 196 M{x} 257 Q{x+13} 230 {x+12} 203','none',TEAL,3)
    fishes(f,4,x=37,y=134,cols=2,dx=66,dy=39,w=36,color=BLUE)
    f.path('M230 255 L230 205 M230 225 L215 208 M230 218 L246 196 M304 255 L304 223 M304 237 L285 219','none',TEAL,5)
    f.fish(222,144,112,41,GOLD)
    f.text(98,298,'Vegetated / Vegetado',13,TEAL,anchor='middle');f.text(282,298,'Reef / Arrecife',15,GOLD,anchor='middle')
    f.footer('Size snapshots do not track movement.','Tamaños observados no rastrean movimiento.')
    save(f,'Conceptual habitat association, not universal species behavior or evidence that the illustrated fish migrated.','Asociación conceptual, no conducta universal ni prueba de migración de peces dibujados.')

    f=Figure(22,'A reserve line is not a fish barrier','Un límite no es barrera para peces')
    f.rect(20,101,340,169,'#103c4b',GRID);f.line(190,101,190,270,GOLD,3,True)
    f.text(98,90,'Inside / Dentro',15,TEAL,anchor='middle');f.text(279,90,'Outside / Fuera',15,BLUE,anchor='middle')
    for x,y,col in [(70,143,TEAL),(129,228,TEAL),(245,143,BLUE),(306,228,BLUE)]:f.circle(x,y,14,'none',col)
    f.fish(149,169,86,31,GOLD)
    f.text(190,307,'Match habitat / Compara hábitats',17,MUTED,anchor='middle')
    f.footer('Management boundaries can be crossed.','Peces pueden cruzar límites de gestión.')
    save(f,'Fictional reserve boundary and sample locations. The fish straddling the line illustrates mobility, not measured movement or a legal boundary.','Límite y sitios ficticios. Pez sobre línea ilustra movilidad, no movimiento medido ni límite legal.')

    f=Figure(23,'Small length bias, larger mass bias','Sesgo de longitud amplifica masa')
    f.bars([('Reference','Referencia',20,TEAL),('Estimated','Estimado',22,BLUE)],maximum=25,y=103,unit=' cm')
    f.text(190,258,'(22 − 20)/20 = +10%',22,TEAL,anchor='middle')
    f.text(190,304,'(22/20)³ − 1 = +33.1%',22,GOLD,anchor='middle')
    f.footer('Cubic model; same coefficient assumed.','Modelo cúbico; se supone igual coeficiente.')
    save(f,'Hypothetical reference-length check. Bars share a zero-to-25 cm scale; modeled mass error assumes exponent three.','Prueba hipotética de longitud conocida. Barras de cero a 25 cm; error de masa supone exponente tres.')

    f=Figure(24,'Richness can hide count differences','Riqueza oculta diferencias de conteo')
    f.table(['Species / Especie','A','B'],[['1','5','50'],['2','3','30'],['3','2','20'],['Total fish / Peces','10','100'],['Richness / Riqueza','3','3']],widths=[20,250,320],y=89)
    f.footer('Same richness; tenfold count difference.','Igual riqueza; conteo diez veces mayor.')
    save(f,'Hypothetical equal-area surveys with three invented species. Richness counts distinct species, not individuals.','Censos hipotéticos de igual área con tres especies inventadas. Riqueza cuenta especies distintas, no individuos.')

    f=Figure(25,'Three misses can occur with presence','Tres fallos pueden ocurrir con presencia')
    f.text(190,96,'p(detect / detectar) = 0.6',20,TEAL,anchor='middle')
    for i in range(3):
        x=24+i*119;f.rect(x,134,94,84,'#103c4b',GRID);f.text(x+47,161,'Visit / Visita',13,MUTED,anchor='middle');f.text(x+47,188,str(i+1),22,TEAL,anchor='middle');f.text(x+47,249,'miss = 0.4',15,GOLD,anchor='middle')
    f.text(190,290,'0.4³ = 0.064 = 6.4%',25,GOLD,anchor='middle')
    f.text(190,321,'miss / no detectar',14,MUTED,anchor='middle')
    f.footer('Conditional on stable presence.','Condicionado a presencia estable.')
    save(f,'Hypothetical independent-visit model with constant detection probability. This is not the probability of presence after observing three zeros.','Modelo hipotético de visitas independientes con detección constante. No es probabilidad de presencia después de tres ceros.')

    f=Figure(26,'Compare changes, not just endpoints','Compara cambios, no solo extremos')
    f.text(20,88,'Fish / Peces per / por 100 m²',13,MUTED)
    for v in [0,5,10,15]:
        y=265-v*10;f.line(55,y,335,y,GRID,1);f.text(45,y+4,str(v),12,MUTED,anchor='end')
    for a,b,col in [(10,7,RED),(10,12,BLUE)]:
        f.line(80,265-a*10,300,265-b*10,col,3);f.circle(80,265-a*10,5,col);f.circle(300,265-b*10,5,col);f.text(313,269-b*10,str(b),15,col)
    f.text(80,288,'Before / Antes',13,anchor='middle');f.text(300,288,'After / Después',13,anchor='middle')
    f.text(20,316,'Impact / Impacto',14,RED);f.text(202,316,'Reference / Referencia',13,BLUE)
    f.footer('(7 − 10) − (12 − 10) = −5 fish/100 m².','Diferencia de cambios: −5 peces/100 m².')
    save(f,'Hypothetical before–after contrast. The arithmetic does not by itself establish causation or count deaths.','Contraste hipotético antes-después. Aritmética sola no establece causalidad ni cuenta muertes.')

    f=Figure(27,'Attraction can change the count','La atracción puede cambiar el conteo')
    for i in range(2):
        x=20+i*185;f.rect(x,111,155,165,'#103c4b',GRID);f.rect(x+12,172,25,28,BLUE);f.circle(x+36,186,7,'none',BLUE)
    f.fish(92,154,46,17,TEAL);f.fish(105,222,46,17,TEAL)
    f.circle(282,190,7,GOLD)
    for x,y in [(263,132),(310,158),(273,223),(309,242),(238,213)]:f.fish(x,y,30,11,TEAL)
    f.text(98,301,'No food / Sin comida',13,TEAL,anchor='middle');f.text(282,301,'Food / Comida',15,GOLD,anchor='middle')
    f.footer('Attraction is not population growth.','Atracción no es crecimiento poblacional.')
    save(f,'Conceptual observation-bias illustration, not instructions to feed wildlife. Baited scientific methods require their own protocol.','Ilustración conceptual de sesgo, no instrucciones de alimentar fauna. Métodos científicos con cebo requieren protocolo propio.')

    f=Figure(28,'A local increase needs context','Un aumento local necesita contexto')
    f.text(190,95,'Fish / Peces per / por 100 m²',15,MUTED,anchor='middle')
    f.bars([('Before','Antes',8,BLUE),('After','Después',12,TEAL)],maximum=16,y=129,unit='')
    f.text(190,302,'(12 − 8)/8 × 100 = 50%',23,GOLD,anchor='middle')
    f.footer('More at one patch can reflect movement.','Más en un parche puede reflejar movimiento.')
    save(f,'Hypothetical treated-site densities on a zero-to-16 scale. A local increase alone does not demonstrate regional recovery or production.','Densidades hipotéticas de sitio tratado en escala de cero a 16. Aumento local solo no demuestra recuperación ni producción regional.')

    f=Figure(29,'Compare catch with its effort','Compara captura con esfuerzo')
    f.table(['Example / Ejemplo','Fish / Peces','Hours / Horas'],[['A','60','3'],['B','100','5']],widths=[20,176,280],y=91)
    f.text(190,235,'60/3 = 100/5 = 20',25,GOLD,anchor='middle')
    f.text(190,278,'fish/hour / peces/hora',20,TEAL,anchor='middle')
    f.text(190,306,'CPUE = catch / effort',17,MUTED,anchor='middle');f.text(190,329,'captura / esfuerzo',15,MUTED,anchor='middle')
    f.footer('Equal rates need not mean equal populations.','Igual tasa no garantiza igual población.')
    save(f,'Fictional arithmetic examples using comparable gear and conditions. CPUE is an index affected by catchability; no classroom capture is proposed.','Ejemplos ficticios con arte y condiciones comparables. CPUE depende de capturabilidad; no propone capturas escolares.')

    f=Figure(30,'Independent replication reduces SE','Replicación independiente reduce EE')
    f.text(190,99,'SE ≈ s / √n',30,TEAL,anchor='middle')
    f.text(190,130,'s = 6 fish / peces per / por 100 m²',14,MUTED,anchor='middle')
    for x,n,root,val in [(25,9,3,2),(207,36,6,1)]:
        f.rect(x,159,148,138,'#103c4b',GRID);f.text(x+74,191,'n = '+str(n),22,TEAL,anchor='middle');f.text(x+74,232,'6 / '+str(root),24,anchor='middle');f.text(x+74,278,'= '+str(val),29,GOLD,anchor='middle')
    f.footer('Same s; independent sampling units.','Misma s; unidades independientes.')
    save(f,'Hypothetical standard errors in fish per 100 m² for a simple mean. SE is standard error, EE in Spanish; complex designs need appropriate estimators.','Errores estándar hipotéticos en peces por 100 m² para media simple. SE equivale a EE; diseños complejos requieren estimadores apropiados.')

    f=Figure(31,'Share methods and local questions','Comparte métodos y preguntas locales')
    for x,label,count,area in [(25,'A',12,60),(207,'B',20,100)]:
        f.rect(x,99,148,190,'#103c4b',GRID);f.text(x+74,129,'Class / Aula '+label,16,TEAL,anchor='middle');f.text(x+74,173,str(count)+' fish / peces',17,anchor='middle');f.text(x+74,213,str(area)+' m²',23,BLUE,anchor='middle');f.text(x+74,264,'= 0.2 fish/m²',18,GOLD,anchor='middle')
    f.text(190,322,'Paper models / Modelos de papel',16,MUTED,anchor='middle')
    f.footer('Equal rates do not equate ecosystems.','Tasas iguales no igualan ecosistemas.')
    save(f,'Two invented classroom models. The values are not expedition observations and do not imply that real habitats are equivalent.','Dos modelos escolares inventados. Valores no son observaciones de expedición ni equivalencia de hábitats reales.')

    f=Figure(32,'Detections are not unique fish','Detecciones no son peces únicos')
    f.text(20,87,'Frames / Fotogramas 1–10',15,MUTED)
    for row,col in enumerate([TEAL,BLUE,GOLD]):
        y=122+row*53;f.text(21,y+5,chr(65+row),18,col)
        f.line(55,y,350,y,col,1)
        for i in range(10):f.circle(55+i*32,y,6,col)
    for i in [0,4,9]:f.text(55+i*32,270,str(i+1),13,MUTED,anchor='middle')
    f.text(190,311,'3 × 10 = 30 detections',23,GOLD,anchor='middle')
    f.footer('Three known fish; thirty detections.','Tres peces conocidos; treinta detecciones.')
    save(f,'Known teaching sequence: each colored row is one model fish seen in all ten frames. Real tracking identities require validation.','Secuencia didáctica conocida: cada fila es un pez modelo visto en diez fotogramas. Identidades reales requieren validación.')
    assert len(out)==32
    return out
