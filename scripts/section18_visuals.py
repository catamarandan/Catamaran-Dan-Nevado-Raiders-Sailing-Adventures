"""Original, lesson-specific bilingual figures for Benthic Surveys.
All numeric datasets and habitat drawings are hypothetical teaching examples.
"""
from section16_visuals import Figure, BG, INK, TEAL, GOLD, MUTED, RED, BLUE, GRID

def grid(f,colors,x=40,y=95,cols=5,step=38,r=11):
    for i,c in enumerate(colors):f.circle(x+(i%cols)*step,y+(i//cols)*step,r,c)

def legend(f,items,y=300):
    for i,(label,col) in enumerate(items):
        x=20+i*175;f.circle(x+5,y-4,5,col);f.text(x+17,y,label,13)

def seafloor(f,y=245):
    f.rect(20,y,340,min(70,330-y),'#514f43',rx=0)
    f.path(f'M20 {y} Q75 {y-14} 120 {y} T225 {y} T360 {y}','none',GOLD,2)

def coral(f,x,y,scale=1,col=TEAL):
    f.a.append(f'<g transform="translate({x} {y}) scale({scale})">')
    f.path('M0 0 L0 -40 M0 -17 L-22 -35 M0 -28 L18 -52 M-22 -35 L-25 -50 M18 -52 L30 -60','none',col,6)
    f.a.append('</g>')

def chart(f,points,xlabels,xlabel,ylabel='Cover % / Cobertura %',ymax=100,xvalues=None):
    f.text(20,91,ylabel,13,MUTED)
    f.line(55,115,55,280,GRID);f.line(55,280,345,280,GRID)
    for v in [0,ymax/2,ymax]:
        y=280-v/ymax*160;f.text(45,y+4,str(int(v)),12,MUTED,anchor='end');f.line(55,y,345,y,GRID,1)
    xy=[]
    for i,v in enumerate(points):
        x=(55+xvalues[i]/max(xvalues)*290) if xvalues else (80+i*120);y=280-v/ymax*160;xy.append((x,y));f.circle(x,y,5,TEAL);f.text(x,y-12,str(v)+'%',15,GOLD,anchor='middle');f.text(x,303,xlabels[i],13,anchor='middle')
    for a,b in zip(xy,xy[1:]):f.line(*a,*b,TEAL,2)
    f.text(200,327,xlabel,13,MUTED,anchor='middle')

def build_panels():
    out={}
    def save(f,en,es):out[f's18-l{f.n:02}.html']=f.finish([en,es])
    f=Figure(1,'Life on and inside the bottom','Vida sobre y dentro del fondo')
    seafloor(f,222);coral(f,100,220,1.1)
    f.fish(232,110,76,28,BLUE)
    f.path('M165 269 Q179 246 190 270 T220 273','none',TEAL,7)
    f.text(25,106,'Water / Agua',15,BLUE)
    f.text(20,143,'Epifauna: on / sobre',14,TEAL);f.line(117,150,104,175)
    f.text(35,317,'Infauna: within / dentro',14,GOLD);f.line(179,302,186,279,GOLD)
    f.footer('A surface photo cannot show all benthos.','Una foto no muestra todo el bentos.')
    save(f,'Conceptual cross-section: exposed and buried benthos require different observation methods. Not to scale.','Corte conceptual: bentos expuesto y enterrado requiere métodos distintos. Sin escala.')

    f=Figure(2,'Sample beyond the coral patch','Muestrea fuera del parche coralino')
    for i in range(6):
        for j in range(4):f.rect(45+i*47,94+j*47,44,44,'#246c65' if i<2 else '#514f43',GRID,0)
    for i,j in [(0,0),(1,2),(3,1),(4,3),(5,0),(2,2)]:f.circle(67+i*47,116+j*47,10,'none',GOLD)
    legend(f,[('Coral patch / Parche',TEAL),('Selected / Elegido',GOLD)],y=313)
    f.footer('Include selected bare-bottom locations.','Incluye el fondo desnudo seleccionado.')
    save(f,'Invented sampling frame with selected cells across a patchy habitat. Symbols illustrate coverage of the frame, not an optimal sample size.','Marco inventado con celdas seleccionadas en hábitat parcheado. Ilustra cobertura del marco, no tamaño muestral óptimo.')

    f=Figure(3,'Keep the sampling hierarchy','Conserva la jerarquía de muestreo')
    for x,label in [(20,'A'),(207,'B')]:
        f.rect(x,89,153,224,'#103c4b',GRID);f.text(x+76,113,'Site / Sitio '+label,16,TEAL,anchor='middle')
        for j in range(2):
            y=143+j*80;f.text(x+12,y,'Transect / Transecto '+str(j+1),12,MUTED)
            for k in range(3):f.rect(x+14+k*43,y+13,34,38,BLUE,rx=2)
    f.footer('2 sites × 2 transects × 3 images = 12.','2 sitios × 2 transectos × 3 fotos = 12.')
    save(f,'Fictional nested design: the 12 blue rectangles are images, not independent sites.','Diseño anidado ficticio: los 12 rectángulos azules son imágenes, no sitios independientes.')

    f=Figure(4,'Estimate cover with points','Estima cobertura con puntos')
    grid(f,[TEAL]*9+[BLUE]*7+[GOLD]*6+[MUTED]*3,x=73,y=97,step=38)
    f.text(274,105,'9 coral',14,TEAL);f.text(274,143,'7 algae',14,BLUE);f.text(274,161,'algas',13,BLUE)
    f.text(274,200,'6 sand',14,GOLD);f.text(274,218,'arena',13,GOLD);f.text(274,257,'3 other',14,MUTED);f.text(274,275,'otros',13,MUTED)
    f.text(190,319,'9 / 25 × 100 = 36%',24,GOLD,anchor='middle')
    f.footer('One point, one visible-surface label.','Un punto, una etiqueta superficial.')
    save(f,'25 hypothetical classified points; colors are point labels, not a drawing of exact habitat area.','25 puntos hipotéticos clasificados; colores son etiquetas, no un mapa del área exacta.')

    f=Figure(5,'Density is count divided by area','Densidad: conteo dividido por área')
    f.rect(75,95,220,185,'none',GOLD,0)
    for x,y in [(113,131),(232,132),(170,188),(115,240),(250,236)]:f.circle(x,y,13,TEAL)
    f.text(190,305,'5 organisms / organismos',18,TEAL,anchor='middle')
    f.text(190,329,'Area / Área = 0.25 m²',17,GOLD,anchor='middle')
    f.footer('5 / 0.25 = 20 organisms per m².','5 / 0,25 = 20 organismos por m².')
    save(f,'Five hypothetical organisms within a defined area. The density is normalized to one square meter; only five were counted.','Cinco organismos hipotéticos en un área definida. La densidad se normaliza a un metro cuadrado; solo se contaron cinco.')

    f=Figure(6,'One image can hide another layer','Una imagen puede ocultar otra capa')
    seafloor(f,284)
    for x in [55,120,190,265,330]:
        f.path(f'M{x} 281 Q{x-30} 190 {x} 154 Q{x+23} 121 {x+15} 102','none',TEAL,9)
    f.rect(126,237,75,44,BLUE,rx=20)
    f.text(25,89,'Canopy / Dosel',15,TEAL)
    f.rect(200,230,158,27,BG,rx=0);f.text(205,250,'Sponge / Esponja',14,BLUE)
    f.text(25,325,'Sediment / Sedimento',15,GOLD)
    f.footer('Separate layers can overlap in cover.','Capas distintas pueden superponerse.')
    save(f,'Conceptual canopy above a sponge and sediment. Topmost cover and separate-layer cover are different measurements.','Dosel conceptual sobre esponja y sedimento. Cobertura superior y de capas separadas son medidas distintas.')

    f=Figure(7,'A pattern is not a cause','Un patrón no es una causa')
    # Numeric depth positions use a proportional horizontal scale.
    chart(f,[60,40,20],['2','5','10'],'Depth / Profundidad (m)',xvalues=[2,5,10])
    f.footer('Fictional sites, not a universal rule.','Sitios ficticios, no una regla universal.')
    save(f,'Hypothetical sites plotted on a numeric depth axis. Other conditions or image quality may explain the pattern.','Sitios hipotéticos en un eje numérico de profundidad. Otras condiciones o calidad pueden explicar el patrón.')

    f=Figure(8,'Convert length before area','Convierte longitud antes que área')
    f.rect(100,102,180,180,'none',TEAL,0)
    f.text(190,91,'50 cm = 0.5 m',17,GOLD,anchor='middle')
    f.text(190,181,'0.5 × 0.5',24,TEAL,anchor='middle');f.text(190,219,'= 0.25 m²',24,TEAL,anchor='middle')
    f.line(84,102,84,282,GOLD);f.text(40,195,'0.5 m',14,GOLD,anchor='middle')
    f.text(190,319,'4 × 0.25 = 1 m²',23,GOLD,anchor='middle')
    f.footer('Four distinct, non-overlapping areas.','Cuatro áreas distintas sin superposición.')
    save(f,'Worked quadrat geometry. Four images of the same footprint do not create four times the surveyed area.','Geometría calculada del cuadrante. Cuatro fotos de la misma huella no cuadruplican área muestreada.')

    f=Figure(9,'Match the tool to the target','Relaciona herramienta y objetivo')
    f.rect(35,95,100,55,'#103c4b',BLUE);f.circle(85,122,17,'none',BLUE)
    f.path('M65 154 L28 221 H151 L105 154','none',BLUE)
    f.line(20,227,175,227,GOLD,3);coral(f,90,226,.5)
    f.text(98,266,'Photo / Foto',17,BLUE,anchor='middle');f.text(98,290,'Surface / Superficie',13,anchor='middle')
    f.rect(210,175,145,63,'#514f43',GOLD,0);f.path('M252 192 Q270 210 285 191','none',TEAL,5)
    f.path('M238 121 V174 H325 V121','none',MUTED,4)
    f.text(282,266,'Sediment sample',15,GOLD,anchor='middle');f.text(282,288,'Muestra de sedimento',13,anchor='middle')
    f.footer('Different tools observe different targets.','Distintas herramientas, distintos objetivos.')
    save(f,'Conceptual comparison, not operating instructions for a sediment sampler. Surface images can miss buried fauna.','Comparación conceptual, no instrucciones de un muestreador. Imágenes superficiales omiten fauna enterrada.')

    f=Figure(10,'Specify the start and spacing','Especifica inicio y espaciado')
    f.text(190,97,'10 m transect / transecto',18,TEAL,anchor='middle')
    f.line(35,176,345,176,TEAL,3)
    for i in range(10):
        x=35+(i+.5)*31;f.circle(x,176,6,GOLD)
    f.text(35,151,'0',14,anchor='middle');f.text(345,151,'10 m',14,anchor='middle')
    f.text(50,210,'0.5',13,GOLD,anchor='middle');f.text(329,210,'9.5 m',13,GOLD,anchor='middle')
    f.text(190,251,'1 m between points / entre puntos',15,anchor='middle')
    f.text(190,294,'10 points / puntos',23,GOLD,anchor='middle')
    f.footer('Whole meters 0–10 would give 11 points.','Metros enteros de 0 a 10 dan 11 puntos.')
    save(f,'Hypothetical half-meter-offset layout. It illustrates endpoint arithmetic, not a mandated field protocol.','Diseño hipotético con inicio a medio metro. Ilustra aritmética de extremos, no un protocolo obligatorio.')

    f=Figure(11,'Zero is not missing data','Cero no significa dato faltante')
    rows=[('Q01','0%','Measured / Medido',TEAL),('Q02','—','No image / Sin foto',MUTED),('Q03','?','Unreadable / Ilegible',GOLD)]
    for i,(name,value,label,col) in enumerate(rows):
        y=96+i*76;f.rect(20,y,340,64,'#103c4b',GRID);f.text(33,y+27,name,16);f.text(111,y+30,value,24,col);f.text(179,y+28,label,14,col)
    f.footer('Keep the value, unit, and reason code.','Conserva valor, unidad y código de motivo.')
    save(f,'Three fictional image records distinguish observed zero, no observation, and an observation that cannot be classified.','Tres registros ficticios distinguen cero observado, falta de observación y observación inclasificable.')

    f=Figure(12,'Calculate an equal-weight mean','Calcula una media con igual peso')
    f.bars([('Quadrat 1','Cuadrante 1',10,TEAL),('Quadrat 2','Cuadrante 2',30,TEAL),('Quadrat 3','Cuadrante 3',50,TEAL)],y=98)
    f.text(190,312,'(10 + 30 + 50) / 3 = 30%',22,GOLD,anchor='middle')
    f.footer('Equal weights; keep individual values.','Pesos iguales; conserva cada valor.')
    save(f,'Hypothetical quadrat cover on a 0–100% bar scale. Equal weighting is an assumption of this example.','Coberturas hipotéticas en barras de 0–100%. Igual ponderación es un supuesto de este ejemplo.')

    f=Figure(13,'Weight by the target area','Pondera por el área objetivo')
    f.rect(20,94,68,55,TEAL,rx=0);f.rect(88,94,272,55,GOLD,rx=0)
    f.text(54,127,'20%',18,BG,anchor='middle');f.text(224,127,'80%',18,BG,anchor='middle')
    f.text(20,177,'Reef / Arrecife: cover / cobertura 40%',15,TEAL)
    f.text(20,207,'Sand / Arena: cover / cobertura 5%',15,GOLD)
    f.text(190,259,'0.20 × 40 + 0.80 × 5',22,anchor='middle')
    f.text(190,300,'= 12%',30,GOLD,anchor='middle')
    f.footer('Area shares are not photo-count shares.','Proporción de área ≠ proporción de fotos.')
    save(f,'Fictional area fractions and within-habitat means. The stacked strip shows area shares, not cover.','Fracciones de área y medias ficticias. La franja apilada muestra proporciones de área, no cobertura.')

    f=Figure(14,'Compare the same season','Compara la misma estación')
    chart(f,[20,25,30],['1','2','3'],'Year / Año (March / Marzo)')
    f.footer('20% → 30% = +10 percentage points.','20% → 30% = +10 puntos porcentuales.')
    save(f,'Hypothetical March observations across three years. The connecting line shows order, not continuous measurement or causal proof.','Observaciones hipotéticas de marzo en tres años. La línea indica orden, no medición continua ni prueba causal.')

    f=Figure(15,'Same mean, different patchiness','Igual media, distinta heterogeneidad')
    f.text(20,92,'Cover % / Cobertura %',14,MUTED)
    for y,label,values in [(158,'A',[20,20,20]),(245,'B',[0,20,40])]:
        f.text(20,y+5,label,20,GOLD);f.line(65,y,345,y,GRID)
        for i,v in enumerate(values):f.circle(65+v*7,y-(i*16 if label=='A' else 0),6,TEAL)
    for v in [0,20,40]:f.text(65+v*7,275,str(v),14,MUTED,anchor='middle')
    f.text(190,317,'Both means / Ambas medias = 20%',18,GOLD,anchor='middle')
    f.footer('Ranges: A = 0; B = 40 percentage points.','Rangos: A = 0; B = 40 puntos porcentuales.')
    save(f,'Fictional dot plots. Vertically stacked dots at 20% in A represent three separate observations, not higher cover.','Gráficos ficticios. Puntos apilados en 20% de A son tres observaciones, no mayor cobertura.')

    f=Figure(16,'Count sites, not just photos','Cuenta sitios, no solo fotos')
    for i in range(3):
        x=20+i*117;f.rect(x,97,106,173,'#103c4b',GRID);f.text(x+53,121,'Site / Sitio',13,TEAL,anchor='middle');f.text(x+53,144,str(i+1),17,TEAL,anchor='middle')
        for j in range(2):
            y=169+j*47;f.line(x+9,y+19,x+96,y+19,GRID)
            for k in range(5):f.rect(x+9+k*18,y,13,15,BLUE,rx=1)
    f.text(190,306,'3 × 2 × 5 = 30 photos / fotos',21,GOLD,anchor='middle')
    f.footer('Three sites; six transects; 30 photos.','Tres sitios; seis transectos; 30 fotos.')
    save(f,'Nested hypothetical design. Each row of blue rectangles is one transect; image count does not equal independent site count.','Diseño anidado hipotético. Cada fila azul es un transecto; fotos no equivalen a sitios independientes.')

    f=Figure(17,'More independent sites, lower SE','Más sitios independientes, menor EE')
    f.text(190,100,'SE ≈ s / √n',30,TEAL,anchor='middle')
    f.text(190,133,'s = 10 percentage points / puntos',15,MUTED,anchor='middle')
    for x,n,val in [(25,4,'5'),(207,16,'2.5')]:
        f.rect(x,163,148,130,'#103c4b',GRID);f.text(x+74,192,'n = '+str(n),20,TEAL,anchor='middle');f.text(x+74,232,'10 / √'+str(n),23,anchor='middle');f.text(x+74,274,'= '+val,25,GOLD,anchor='middle')
    f.footer('Assumes independence and the same s.','Supone independencia y la misma s.')
    save(f,'Hypothetical standard errors in percentage points; SE is standard error (EE in Spanish). The formula does not correct selection bias.','Errores estándar hipotéticos en puntos porcentuales; SE equivale a EE. La fórmula no corrige sesgo de selección.')

    f=Figure(18,'Measure the coral segments','Mide los segmentos coralinos')
    f.text(190,93,'20 m line / línea',18,TEAL,anchor='middle')
    f.rect(30,141,320,27,GRID,rx=0)
    for a,b in [(2,4),(10,12)]:f.rect(30+a*16,141,(b-a)*16,27,TEAL,rx=0)
    for v in [0,2,4,10,12,20]:
        x=30+v*16;f.line(x,176,x,184,MUTED,1);f.text(x,205,str(v),13,MUTED,anchor='middle')
    f.text(190,251,'(4 − 2) + (12 − 10) = 4 m',21,TEAL,anchor='middle')
    f.text(190,301,'4 / 20 × 100 = 20%',25,GOLD,anchor='middle')
    f.footer('Length / total length gives line cover.','Longitud / longitud total da cobertura.')
    save(f,'Hypothetical line-intercept example, with distance labels in meters and teal coral segments.','Ejemplo hipotético de intercepción lineal, con distancias en metros y segmentos coralinos turquesa.')

    f=Figure(19,'Points are not colonies','Los puntos no son colonias')
    for y,label,n in [(108,'Before / Antes',6),(220,'After / Después',8)]:
        f.text(20,y-20,label,15,TEAL);grid(f,[TEAL]*n+[GRID]*(20-n),x=45,y=y,cols=10,step=31,r=8)
        f.text(190,y+66,f'{n}/20 = {n*5}%',19,GOLD,anchor='middle')
    f.footer('+10 percentage points; +33.3% relative.','+10 puntos; +33,3% relativo.')
    save(f,'Two hypothetical 20-point surveys: 30% to 40% cover. More coral hits do not establish more colonies.','Dos muestreos hipotéticos de 20 puntos: cobertura de 30% a 40%. Más puntos coralinos no prueban más colonias.')

    f=Figure(20,'Compare methods before regions','Compara métodos antes que regiones')
    f.text(97,100,'Field points',16,TEAL,anchor='middle');f.text(97,122,'Puntos en campo',13,MUTED,anchor='middle')
    f.line(25,190,170,190,TEAL,3)
    for x in [35,65,95,125,155]:f.circle(x,190,7,GOLD)
    f.text(97,268,'Atlantic example',14,TEAL,anchor='middle');f.text(97,289,'Ejemplo atlántico',13,MUTED,anchor='middle')
    f.text(283,100,'Image points',16,BLUE,anchor='middle');f.text(283,122,'Puntos en imagen',13,MUTED,anchor='middle')
    f.rect(214,145,136,89,'#103c4b',BLUE)
    for x,y in [(235,164),(280,174),(329,159),(250,212),(312,214)]:f.circle(x,y,5,GOLD)
    f.text(283,268,'Pacific example',14,BLUE,anchor='middle');f.text(283,289,'Ejemplo pacífico',13,MUTED,anchor='middle')
    f.footer('Check the regional protocol version.','Comprueba la versión regional.')
    save(f,'Conceptual NCRMP method comparison, not a claim that all surveys in either ocean use one method.','Comparación conceptual de métodos NCRMP; no afirma que todos los muestreos de cada océano usen un método único.')

    f=Figure(21,'Count shoots, then divide by area','Cuenta brotes y divide por área')
    f.rect(47,91,286,177,'none',GOLD,0)
    for i in range(40):
        x=65+(i%8)*34;y=115+(i//8)*31;f.path(f'M{x} {y+12} Q{x-7} {y} {x-9} {y-7} M{x} {y+12} Q{x+6} {y} {x+8} {y-9}','none',TEAL,2)
    f.text(190,295,'40 shoots / brotes in / en 0.25 m²',17,TEAL,anchor='middle')
    f.text(190,325,'40 / 0.25 = 160 shoots/m²',21,GOLD,anchor='middle')
    f.footer('Shoots can share a connected rhizome.','Brotes pueden compartir un rizoma.')
    save(f,'Forty hypothetical shoot symbols. Shoot density is not automatically the density of genetically distinct plants.','Cuarenta símbolos hipotéticos de brotes. Su densidad no es automáticamente la de plantas genéticamente distintas.')

    f=Figure(22,'Show the area your data represent','Muestra el área que representan')
    for i in range(4):
        x=88+(i%2)*104;y=91+(i//2)*93;f.rect(x,y,100,89,TEAL if i%2==0 else GRID,rx=0)
        
        if i%2==0:f.path(f'M{x+32} {y+43} L{x+46} {y+57} L{x+71} {y+29}','none',BG,4)
        else:f.text(x+50,y+50,'?',30,MUTED,anchor='middle')
    f.text(190,302,'2 of / de 4 equal cells / celdas iguales',15,anchor='middle')
    f.footer('The excluded half is not measured.','La mitad excluida no está medida.')
    save(f,'Fictional equal-area reserve cells: teal cells are in the sampled frame; gray cells are excluded. Neither color indicates habitat quality.','Celdas ficticias de igual área: turquesa dentro del marco muestreado; gris excluida. Colores no indican calidad ecológica.')

    f=Figure(23,'Agreement is not accuracy','Concordancia no es exactitud')
    grid(f,[TEAL]*90+[RED]*10,x=37,y=95,cols=10,step=19,r=6)
    f.text(248,145,'90 agree',17,TEAL);f.text(248,168,'coinciden',14,TEAL)
    f.text(248,220,'10 differ',17,RED);f.text(248,243,'difieren',14,RED)
    f.text(190,319,'90 / 100 = 90%',25,GOLD,anchor='middle')
    f.footer('Shared labels can still share an error.','Etiquetas iguales pueden compartir error.')
    save(f,'Hypothetical 100-point observer comparison. Agreement is not accuracy against independently reviewed reference labels.','Comparación hipotética de 100 puntos. Concordancia no es exactitud frente a referencias revisadas independientemente.')

    f=Figure(24,'More colonies, less cover','Más colonias, menos cobertura')
    from math import sqrt,pi
    for x,n,cover in [(25,4,40),(210,8,20)]:
        f.rect(x,109,140,140,'#103c4b',GRID,0);r=sqrt((cover/100)*140*140/n/pi)
        for i in range(n):
            cx=x+(35+(i%2)*70 if n==4 else 18+(i%4)*35);cy=144+(i//(2 if n==4 else 4))*70;f.circle(cx,cy,r,TEAL)
        f.text(x+70,282,str(n)+' colonies',17,TEAL,anchor='middle');f.text(x+70,303,'colonias',13,MUTED,anchor='middle');f.text(x+70,329,str(cover)+'% cover / cobertura',14,GOLD,anchor='middle')
    f.footer('Equal plot area; different colony sizes.','Igual área; tamaños de colonia distintos.')
    save(f,'Idealized circular colonies in equal-area plots. Circle areas total 40% and 20% of the respective plot areas.','Colonias circulares idealizadas en parcelas iguales. Círculos suman 40% y 20% del área respectiva.')

    f=Figure(25,'Keep unknown points visible','Mantén visibles puntos desconocidos')
    grid(f,[TEAL]*6+[BLUE]*6+[MUTED]*8,x=43,y=100,cols=5,step=35,r=10)
    f.text(232,100,'6 coral',16,TEAL);f.text(232,146,'6 non-coral',15,BLUE);f.text(232,168,'no coral',13,BLUE)
    f.text(232,216,'8 unknown',15,MUTED);f.text(232,238,'desconocidos',13,MUTED)
    f.text(190,281,'Classified / Clasificados: 6/12 = 50%',16,anchor='middle')
    f.text(190,319,'All / Todos: 30% to / a 70%',22,GOLD,anchor='middle')
    f.footer('These are missing-label bounds, not a CI.','Límites por etiquetas faltantes, no un IC.')
    save(f,'Hypothetical bounds for 20 selected points. Six confirmed coral hits give 30%; adding eight possible hits gives 70%. CI means confidence interval.','Límites hipotéticos de 20 puntos: seis coralinos dan 30%; ocho posibles adicionales dan 70%. IC significa intervalo de confianza.')

    f=Figure(26,'Compare changes with a reference','Compara cambios con una referencia')
    f.text(20,88,'Cover % / Cobertura %',13,MUTED)
    for v in [0,20,40]:
        y=265-v*3.5;f.text(42,y+4,str(v),12,MUTED,anchor='end');f.line(52,y,335,y,GRID,1)
    for a,b,col in [(20,30,TEAL),(20,25,BLUE)]:
        f.line(80,265-a*3.5,300,265-b*3.5,col,3);f.circle(80,265-a*3.5,5,col);f.circle(300,265-b*3.5,5,col);f.text(315,269-b*3.5,str(b),14,col)
    f.text(80,289,'Before / Antes',13,anchor='middle');f.text(300,289,'After / Después',13,anchor='middle')
    f.text(20,316,'Intervention / Intervención',13,TEAL);f.text(225,316,'Reference / Referencia',12,BLUE)
    f.footer('(30 − 20) − (25 − 20) = 5 points.','(30 − 20) − (25 − 20) = 5 puntos.')
    save(f,'Hypothetical difference in changes, in percentage points. This calculation alone does not establish an intervention effect.','Diferencia hipotética de cambios en puntos porcentuales. Este cálculo solo no establece efecto de intervención.')

    f=Figure(27,'Observe without changing the scene','Observa sin cambiar el escenario')
    f.rect(44,100,90,48,'#103c4b',BLUE);f.circle(89,124,14,'none',BLUE)
    f.path('M66 153 L38 211 M112 153 L141 211','none',BLUE)
    coral(f,90,275,.9);f.line(22,280,171,280,GOLD,2)
    f.text(96,309,'No contact / Sin contacto',12,TEAL,anchor='middle')
    f.path('M250 103 L250 174 L302 188 L296 213 L231 206 L222 170 Z','#58413e',RED,2)
    coral(f,267,277,.65,RED);f.path('M235 234 L302 264 M302 234 L235 264','none',RED,3)
    f.line(210,280,359,280,GOLD,2);f.text(284,309,'Disturbed / Alterado',13,RED,anchor='middle')
    f.footer('Do not create the impact you measure.','No crees el impacto que estás midiendo.')
    save(f,'Conceptual contact-disturbance comparison, not a diving procedure. Use suitable existing evidence for classroom work.','Comparación conceptual de perturbación por contacto, no procedimiento de buceo. Usa pruebas existentes apropiadas en clase.')

    f=Figure(28,'Track the whole known cohort','Sigue toda la cohorte conocida')
    grid(f,[TEAL]*18+[RED]*6,x=55,y=104,cols=6,step=53,r=12)
    f.text(20,299,'18 alive / vivas',15,TEAL);f.text(208,299,'6 dead / muertas',15,RED)
    f.footer('18 / 24 × 100 = 75% observed survival.','18 / 24 × 100 = 75% de supervivencia.')
    save(f,'Fictional cohort with all 24 statuses assessed. Missing or unassessable colonies would need separate handling.','Cohorte ficticia con los 24 estados evaluados. Colonias faltantes o no evaluables requieren tratamiento separado.')

    f=Figure(29,'Different bottoms, different views','Fondos distintos, vistas distintas')
    f.path('M20 234 L55 201 L92 231 L132 195 L174 235 V285 H20 Z','#4d5c65',MUTED)
    for x,y in [(55,201),(132,195)]:coral(f,x,y,.6)
    f.rect(206,227,151,58,'#514f43',GOLD,0)
    for x,y in [(224,248),(272,264),(315,245)]:f.path(f'M{x} {y} q10 -13 20 0','none',TEAL,5)
    f.text(97,110,'Hard bottom',17,TEAL,anchor='middle');f.text(97,133,'Fondo duro',14,MUTED,anchor='middle')
    f.text(282,110,'Soft sediment',17,GOLD,anchor='middle');f.text(282,133,'Sedimento blando',14,MUTED,anchor='middle')
    f.text(97,315,'Surface / Superficie',13,anchor='middle');f.text(282,315,'Buried / Enterrado',13,anchor='middle')
    f.footer('An unmatched species list is not a fair test.','Listas incompatibles no comparan bien.')
    save(f,'Conceptual exposed versus buried organisms. Method, area, processing, and identification limits affect comparisons.','Organismos expuestos y enterrados conceptuales. Método, área, procesamiento e identificación afectan comparaciones.')

    f=Figure(30,'Three misses do not prove absence','Tres fallos no prueban ausencia')
    f.text(190,95,'p(detect / detectar) = 0.5',19,TEAL,anchor='middle')
    outcomes=['DDD','DDM','DMD','DMM','MDD','MDM','MMD','MMM']
    for i,s in enumerate(outcomes):
        x=55+(i%4)*90;y=143+(i//4)*66;f.circle(x,y,26,RED if s=='MMM' else '#103c4b',GRID);f.text(x,y+5,s,15,BG if s=='MMM' else INK,anchor='middle')
    f.text(20,259,'D: detect / detectar; M: miss / no detectar',13,MUTED)
    f.text(190,306,'(1 − 0.5)³ = 12.5%',25,GOLD,anchor='middle')
    f.footer('Independent visits; target stays present.','Visitas independientes; presencia estable.')
    save(f,'Eight equally likely sequences under a fictional three-visit detection model. Only MMM misses on every visit.','Ocho secuencias equiprobables bajo modelo ficticio de tres visitas. Solo MMM omite detección en todas.')

    f=Figure(31,'Shared math, local questions','Matemática común, preguntas locales')
    for x,en,es in [(20,'Seagrass','Pasto marino'),(207,'Grass','Hierba')]:
        f.text(x+76,94,en,18,TEAL,anchor='middle');f.text(x+76,116,es,14,MUTED,anchor='middle')
        grid(f,[TEAL]*10+[GRID]*15,x=x+18,y=146,cols=5,step=29,r=8)
        f.text(x+76,310,'10/25 = 40%',21,GOLD,anchor='middle')
    f.footer('Equal fractions do not equate habitats.','Fracciones iguales no igualan hábitats.')
    save(f,'Fictional school comparisons. Each class develops its own local question and shares methods, evidence, and uncertainty.','Comparaciones escolares ficticias. Cada aula desarrolla su pregunta local y comparte métodos, pruebas e incertidumbre.')

    f=Figure(32,'Precision differs from recall','Precisión difiere de sensibilidad')
    f.text(242,88,'Reference / Referencia',14,TEAL,anchor='middle')
    f.text(187,114,'C',17);f.text(277,114,'NC',17)
    f.text(20,163,'Predicted',13,MUTED);f.text(20,183,'Predicción',13,MUTED)
    for i,row in enumerate([[8,2],[8,22]]):
        f.text(111,164+i*66,['C','NC'][i],16)
        for j,v in enumerate(row):
            f.rect(147+j*90,130+i*66,75,53,TEAL if i==j else '#58413e');f.text(184+j*90,166+i*66,str(v),25,BG if i==j else INK,anchor='middle')
    f.text(20,274,'C: coral; NC: non-coral / no coral',13,MUTED)
    f.text(20,300,'Precision / Precisión: 8/10 = 80%',15,GOLD)
    f.text(20,325,'Recall / Sensibilidad: 8/16 = 50%',15,GOLD)
    f.footer('Overall accuracy: (8 + 22)/40 = 75%.','Exactitud total: (8 + 22)/40 = 75%.')
    save(f,'Hypothetical 40-point confusion matrix: rows are model predictions, columns reviewed reference labels.','Matriz hipotética de 40 puntos: filas son predicciones del modelo; columnas, referencias revisadas.')
    assert len(out)==32
    return out
