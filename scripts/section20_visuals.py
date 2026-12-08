"""Original bilingual teaching panels for Section 20.
All numbers and station layouts are hypothetical, not expedition observations.
"""
from section16_visuals import Figure,BG,INK,TEAL,GOLD,MUTED,RED,BLUE,GRID

def eq(f,lines,y=115):
    for s in lines:
        f.text(190,y,s,22,GOLD,anchor='middle');y+=43

def box(f,x,y,w,h,en,es,color=TEAL):
    f.rect(x,y,w,h,'#103c4b',color)
    f.text(x+w/2,y+23,en,16,color,anchor='middle')
    f.text(x+w/2,y+44,es,13,MUTED,anchor='middle')

def series(f,values,labels,maximum,unit,minimum=0,first_label_dx=0):
    x0,x1,y0,y1=55,340,110,280
    f.text(20,88,unit,14,TEAL)
    for v in [minimum,(minimum+maximum)/2,maximum]:
        y=y1-(v-minimum)/(maximum-minimum)*(y1-y0)
        f.line(x0,y,x1,y,GRID,1);f.text(45,y+5,f'{v:g}',13,MUTED,anchor='end')
    f.line(x0,y0,x0,y1,MUTED,1);f.line(x0,y1,x1,y1,MUTED,1)
    pts=[]
    for i,v in enumerate(values):
        x=x0+i*(x1-x0)/(len(values)-1);y=y1-(v-minimum)/(maximum-minimum)*(y1-y0)
        if pts:f.line(*pts[-1],x,y,TEAL,2)
        pts.append((x,y));f.circle(x,y,4,GOLD);f.text(x+(first_label_dx if i==0 else 0),y-12,f'{v:g}',15,GOLD,anchor='middle');f.text(x,304,labels[i],13,anchor='middle')

def build_panels():
    out={}
    def save(f,en,es):out[f's20-l{f.n:02}.html']=f.finish([en,es])
    f=Figure(1,'One sample, several properties','Una muestra, varias propiedades')
    f.table(['Property / Propiedad','Value / Valor'],[['Temperature / Temperatura','25 °C'],['Oxygen / Oxígeno','6 mg/L'],['pH','8.0'],['Salinity / Salinidad SP','35']],widths=[20,280],y=96)
    f.text(190,308,'Context gives numbers meaning.',16,TEAL,anchor='middle')
    f.footer('Example values do not certify safety.','Valores de ejemplo no certifican seguridad.')
    save(f,'Hypothetical measurement card. Practical salinity is dimensionless. No safety assessment is implied.','Tarjeta hipotética. Salinidad práctica es adimensional. No implica evaluación de seguridad.')

    f=Figure(2,'Pair places across visits','Empareja lugares entre visitas')
    f.text(135,98,'Before / Antes',14,TEAL,anchor='middle');f.text(290,98,'After / Después',14,BLUE,anchor='middle')
    for y,s in [(145,'A'),(239,'B')]:
        f.text(23,y+8,s,25,GOLD);f.line(135,y,290,y,GRID,3)
        for x in [135,290]:f.circle(x,y,23,'#103c4b',TEAL);f.text(x,y+6,s,18,TEAL,anchor='middle')
    f.text(190,315,'2 sites × 2 visits = 4 records',20,GOLD,anchor='middle')
    f.footer('Four records; two distinct sites.','Cuatro registros; dos sitios distintos.')
    save(f,'Proposed paired sampling design; connecting lines preserve site identity across visits, not water flow.','Diseño apareado propuesto; líneas conservan identidad del sitio entre visitas, no flujo de agua.')

    f=Figure(3,'Follow the evidence chain','Sigue la cadena de pruebas')
    for i,(en,es) in enumerate([('Event W01','Evento W01'),('Bottle B01','Botella B01'),('Laboratory result','Resultado de laboratorio'),('Reviewed dataset','Conjunto revisado')]):
        y=79+i*63;box(f,55,y,270,53,en,es)
        if i<3:f.line(190,y+53,190,y+63,GOLD)
    f.footer('Keep IDs and the correction history.','Conserva identificadores y correcciones.')
    save(f,'A schematic record chain connects a sampling event to its result. It is not a laboratory processing protocol.','Cadena esquemática vincula evento con resultado. No es protocolo de procesamiento de laboratorio.')

    f=Figure(4,'An oxygen balance can cancel','Un balance de oxígeno se compensa')
    f.table(['Change / Cambio','mg/L'],[['Start / Inicio','6'],['Photosynthesis / Fotosíntesis','+2'],['Exchange / Intercambio','+1'],['Respiration / Respiración','−3']],widths=[20,320],y=91)
    f.text(190,302,'6 + 2 + 1 − 3 = 6 mg/L',23,GOLD,anchor='middle')
    f.footer('Same endpoint does not mean inactivity.','Igual valor final no implica inactividad.')
    save(f,'Fixed-volume teaching model over one interval. All additions and losses are assumed concentration changes.','Modelo didáctico de volumen fijo en un intervalo. Todos los aportes y pérdidas son cambios supuestos de concentración.')

    f=Figure(5,'Concentration versus saturation','Concentración frente a saturación')
    f.text(190,95,'Measured / Medido = 6 mg/L',18,TEAL,anchor='middle')
    f.bars([('6 ÷ 8 × 100','A',75,TEAL),('6 ÷ 10 × 100','B',60,BLUE)],maximum=100,y=131)
    f.text(190,300,'Saturation / Saturación (%)',17,GOLD,anchor='middle')
    f.footer('Same numerator; different equilibria.','Mismo numerador; distintos equilibrios.')
    save(f,'Zero-to-100% bar scale. Equilibrium concentrations 8 and 10 mg/L are supplied teaching inputs, not a temperature solubility table.','Barras de cero a 100%. Equilibrios 8 y 10 mg/L son datos didácticos, no tabla de solubilidad por temperatura.')

    f=Figure(6,'A small pH change, a large ratio','Pequeño cambio de pH, gran razón')
    box(f,25,90,145,65,'pH 8.1','Initial / Inicial');box(f,210,90,145,65,'pH 7.8','Later / Posterior',BLUE)
    eq(f,['Decrease / Descenso = 0.3','Ratio / Razón = 10^0.3','≈ 2.00'],y=207)
    f.footer('Compare values on the same pH scale.','Compara valores en la misma escala de pH.')
    save(f,'Hypothetical logarithmic comparison. Ratio refers to the hydrogen-ion measure defined by the chosen consistent scale.','Comparación logarítmica hipotética. Razón se refiere a medida de iones hidrógeno definida por escala coherente elegida.')

    f=Figure(7,'Convert units, not water chemistry','Convierte unidades, no química')
    eq(f,['1 mS/cm = 1,000 µS/cm','50 mS/cm','=', '50,000 µS/cm'],y=105)
    f.text(190,303,'Conductivity / Conductividad',16,TEAL,anchor='middle')
    f.footer('This is not a salinity conversion.','Esto no es conversión a salinidad.')
    save(f,'Exact SI-prefix conversion for the same conductivity value. Practical salinity requires its own defined calculation.','Conversión exacta de prefijos SI del mismo valor. Salinidad práctica requiere cálculo definido propio.')

    f=Figure(8,'Keep the nutrient reporting basis','Conserva la base del nutriente')
    eq(f,['0.020 mg/L = 20 µg/L'],y=110)
    f.line(30,142,350,142,GRID)
    f.text(190,178,'Nitrate-N / Nitrato-N',18,TEAL,anchor='middle')
    f.text(190,211,'0.14 mg N/L × (62/14)',23,GOLD,anchor='middle')
    f.text(190,255,'≈ 0.62 mg NO3−/L',25,GOLD,anchor='middle')
    f.text(190,294,'Nitrate ion / Ion nitrato',17,BLUE,anchor='middle')
    f.footer('Same sample; different mass basis.','Misma muestra; distinta base de masa.')
    save(f,'Two separate conversions: unit prefix and nitrate reporting basis. Rounded atomic masses 14 and 62 explain the factor 4.43.','Dos conversiones: prefijo y base de nitrato. Masas atómicas redondeadas 14 y 62 explican factor 4,43.')

    f=Figure(9,'Turbidity measures scattered light','Turbidez mide luz dispersada')
    f.rect(125,125,135,132,'#103c4b',BLUE)
    for x,y in [(155,154),(209,175),(179,210),(236,227),(143,243)]:f.circle(x,y,5,GOLD)
    f.rect(20,177,63,30,GRID);f.text(51,164,'Light / Luz',13,TEAL,anchor='middle');f.line(83,192,180,192,TEAL,3)
    f.line(180,192,180,281,GOLD,3);f.rect(135,282,90,30,GRID);f.text(243,301,'Detector',13,TEAL)
    f.line(192,192,192,204,MUTED,1);f.line(180,204,192,204,MUTED,1)
    f.text(280,201,'90°',17,GOLD)
    f.footer('Optical response is not sediment mass.','Respuesta óptica no es masa de sedimento.')
    save(f,'Conceptual right-angle scattering geometry. Particle sizes, optical methods and calibration affect the response; not an instrument specification.','Geometría conceptual de dispersión a ángulo recto. Tamaños, métodos y calibración influyen; no especificación instrumental.')

    f=Figure(10,'Watch a sensor approach stability','Observa estabilización del sensor')
    series(f,[20,21,21.4,21.4],['1','2','3','4'],22,'Temperature / Temperatura (°C)',minimum=19)
    f.text(190,325,'Reading / Lectura',14,MUTED,anchor='middle')
    f.footer('Stable readings still need accuracy checks.','Lecturas estables aún necesitan verificación.')
    save(f,'Hypothetical sequential readings with a deliberately restricted 19–22 °C axis. No universal stabilization duration or tolerance is implied.','Lecturas secuenciales hipotéticas con eje limitado de 19–22 °C. No implica duración ni tolerancia universal.')

    f=Figure(11,'Give every measurement context','Da contexto a cada medición')
    f.table(['Field / Campo','Record / Registro'],[['Event / Evento','W01'],['Site / Sitio','A'],['Time / Hora','14:00 UTC'],['Depth / Profundidad','0.5 m'],['Oxygen / Oxígeno','6.2 mg/L']],widths=[20,240],y=91)
    f.footer('Depth is below the water surface.','Profundidad referida a superficie del agua.')
    save(f,'Fictional record excerpt; a complete dataset also keeps date, location, method, instrument and quality status.','Extracto ficticio; conjunto completo conserva fecha, ubicación, método, instrumento y calidad.')

    f=Figure(12,'A mean can hide an event','Una media puede ocultar un evento')
    series(f,[2,2,3,3,20],['1','2','3','4','5'],24,'Turbidity / Turbidez (FNU)')
    f.text(190,327,'Mean / Media 6; median / mediana 3',16,GOLD,anchor='middle')
    f.footer('Investigate 20 before excluding it.','Investiga 20 antes de excluirlo.')
    save(f,'Five hypothetical readings. Connected points show order, not measured behavior between samples. Axis starts at zero.','Cinco lecturas hipotéticas. Líneas muestran orden, no comportamiento medido entre muestras. Eje empieza en cero.')

    f=Figure(13,'An estuarine salinity gradient','Un gradiente salino estuarino')
    f.text(25,98,'Inland / Interior',14,TEAL);f.text(355,98,'Ocean / Océano',14,BLUE,anchor='end')
    f.rect(25,118,330,90,'#103c4b',GRID)
    for x,label,v,col in [(65,'A',5,TEAL),(190,'B',20,GOLD),(315,'C',34,BLUE)]:
        f.circle(x,164,24,'none',col);f.text(x,170,label,19,col,anchor='middle');f.text(x,243,str(v),30,col,anchor='middle')
    f.text(190,294,'Practical salinity / Salinidad práctica',16,MUTED,anchor='middle')
    f.footer('A spatial gradient is not a pollution verdict.','Un gradiente no es veredicto de contaminación.')
    save(f,'Three hypothetical surface stations; positions are schematic and practical salinity is dimensionless.','Tres estaciones superficiales hipotéticas; posiciones esquemáticas y salinidad práctica adimensional.')

    f=Figure(14,'Oxygen changes through the day','Oxígeno cambia durante el día')
    series(f,[5,7,9,6],['06:00','12:00','18:00','24:00'],10,'DO / Oxígeno disuelto (mg/L)')
    f.text(190,326,'Range / Rango = 9 − 5 = 4 mg/L',18,GOLD,anchor='middle')
    f.footer('A noon visit can miss the low value.','Visitar al mediodía puede omitir el mínimo.')
    save(f,'Invented daily observations on a zero-based axis; 24:00 means the end of this day. Lines do not measure unsampled moments.','Observaciones diarias inventadas, eje desde cero; 24:00 es final del día. Líneas no miden momentos sin muestra.')

    f=Figure(15,'Measure replicate agreement','Mide concordancia de réplicas')
    box(f,25,87,145,66,'4.8 mg/L','Replicate / Réplica A');box(f,210,87,145,66,'5.2 mg/L','Replicate / Réplica B',BLUE)
    eq(f,['Mean / Media = 5.0','Difference / Diferencia = 0.4','RPD = 100 × 0.4/5 = 8%'],y=201)
    f.footer('Agreement does not establish accuracy.','Concordancia no establece exactitud.')
    save(f,'Hypothetical pair. RPD is relative percent difference (DPR in Spanish), not a universal acceptance criterion.','Par hipotético. DPR es diferencia porcentual relativa, no criterio universal de aceptación.')

    f=Figure(16,'Records are nested within sites','Registros están anidados en sitios')
    for x,label in [(25,'A'),(210,'B')]:
        f.rect(x,91,145,182,'#103c4b',GRID);f.text(x+72,118,'Site / Sitio '+label,16,TEAL,anchor='middle')
        for d in range(3):
            y=149+d*43;f.text(x+12,y+5,'D'+str(d+1),13,MUTED)
            for t in range(4):f.circle(x+55+t*22,y,6,BLUE)
    f.text(190,306,'2 × 3 × 4 = 24 records',22,GOLD,anchor='middle')
    f.footer('Two sites; three depths; four visits.','Dos sitios; tres profundidades; cuatro visitas.')
    save(f,'Each dot is one planned site-depth-visit record for one variable. D marks depth; dots are not independent sites.','Cada punto es registro previsto sitio-profundidad-visita de una variable. D indica profundidad; puntos no son sitios independientes.')

    f=Figure(17,'Mix mass before dividing by volume','Mezcla masa antes de dividir')
    box(f,25,88,145,62,'1 L × 10 mg/L','10 mg',TEAL);box(f,210,88,145,62,'3 L × 30 mg/L','90 mg',BLUE)
    eq(f,['Total / Total = 100 mg','Volume / Volumen = 4 L','C = 100/4 = 25 mg/L'],y=199)
    f.footer('Conservative solute; volumes add.','Soluto conservativo; volúmenes aditivos.')
    save(f,'Hypothetical mass balance for a nonreacting dissolved constituent. Not a formula for averaging pH. Cards are not volume-scaled vessels.','Balance hipotético de sustancia disuelta sin reacción. No fórmula para promediar pH. Tarjetas no representan volúmenes a escala.')

    f=Figure(18,'Concentration × flow gives load','Concentración × caudal da carga')
    f.table(['Input / Dato','Value / Valor'],[['Concentration / Concentración','2 mg/L'],['Flow / Caudal','3 m³/s']],widths=[20,290],y=95)
    eq(f,['Load / Carga = C × Q × 86.4','2 × 3 × 86.4','518.4 kg/day / kg/día'],y=225)
    f.footer('A rate is not a measured daily total.','Una tasa no es total diario medido.')
    save(f,'Hypothetical instantaneous load rate. The 86.4 factor applies only to C in mg/L, Q in m³/s, and rate in kg/day.','Tasa instantánea hipotética. Factor 86,4 solo para C en mg/L, Q en m³/s y tasa en kg/día.')

    f=Figure(19,'A storm pulse needs investigation','Un pulso de tormenta se investiga')
    series(f,[5,40,12],['Before','During','After'],50,'Turbidity / Turbidez (FNU)')
    f.text(55,323,'Antes',13,MUTED,anchor='middle');f.text(197,323,'Durante',13,MUTED,anchor='middle');f.text(340,323,'Después',13,MUTED,anchor='middle')
    f.footer('40/5 = 8 times the initial reading.','40/5 = 8 veces la lectura inicial.')
    save(f,'Fictional event sequence; horizontal spacing denotes observation order, not equal elapsed time. No source is identified.','Secuencia ficticia; espacio horizontal indica orden, no igual tiempo transcurrido. No identifica fuente.')

    f=Figure(20,'Different waters, different baselines','Distintas aguas, distintas referencias')
    box(f,25,96,145,102,'Fresh / Dulce','0.5 mS/cm',TEAL);box(f,210,96,145,102,'Marine / Marina','50 mS/cm',BLUE)
    f.text(190,238,'Both at / Ambas a 25 °C',18,TEAL,anchor='middle')
    f.text(190,291,'50/0.5 = 100',28,GOLD,anchor='middle')
    f.footer('A conductivity ratio is not a health score.','Razón de conductividad no puntúa salud.')
    save(f,'Invented specific-conductance comparison at a common reference temperature, not regional reference limits.','Comparación inventada de conductancia específica a temperatura común, no límites regionales.')

    f=Figure(21,'Connect coast, channel and reef','Conecta costa, canal y arrecife')
    f.path('M20 110 Q80 140 100 205 Q65 285 20 315','#385a54',TEAL)
    for x,y,en,es in [(125,125,'Nearshore','Costa'),(218,214,'Channel','Canal'),(305,290,'Reef','Arrecife')]:
        f.circle(x,y,10,GOLD);f.text(x+19 if x<260 else x-19,y-10,en,15,TEAL,anchor='start' if x<260 else 'end');f.text(x+19 if x<260 else x-19,y+10,es,13,MUTED,anchor='start' if x<260 else 'end')
    f.line(125,125,218,214,GRID,1,True);f.line(218,214,305,290,GRID,1,True)
    f.footer('Record depth, tide, weather and time.','Registra profundidad, marea, tiempo y hora.')
    save(f,'Proposed station types for discussion, not a map of actual Florida Keys stations or expedition measurements; no geographic scale.','Tipos de estación propuestos, no mapa de estaciones reales de Cayos ni mediciones de expedición; sin escala geográfica.')

    f=Figure(22,'Show uncertainty beside a trigger','Muestra incertidumbre junto al umbral')
    x=lambda v:50+(v-3)*280/1.5
    for v in [3,3.5,4,4.5]:
        f.line(x(v),260,x(v),270,MUTED,1);f.text(x(v),293,str(v),15,MUTED,anchor='middle')
    f.line(50,260,330,260,MUTED,1);f.line(x(4),115,x(4),260,RED,2,True)
    f.line(x(3.5),195,x(4.1),195,TEAL,5)
    for v in [3.5,4.1]:f.line(x(v),180,x(v),210,TEAL,2)
    f.circle(x(3.8),195,7,GOLD);f.rect(x(3.8)-65,143,130,29,BG,rx=0);f.text(x(3.8),167,'3.8 ± 0.3',22,GOLD,anchor='middle')
    f.text(x(4),100,'4.0',20,RED,anchor='middle');f.text(190,322,'Oxygen / Oxígeno (mg/L)',16,MUTED,anchor='middle')
    f.footer('Illustrative trigger, not a legal standard.','Umbral ilustrativo, no norma legal.')
    save(f,'Hypothetical interval from 3.5 to 4.1 mg/L crosses an invented review trigger of 4.0. No confidence level is assigned to this illustrative interval.','Intervalo hipotético 3,5–4,1 mg/L cruza umbral inventado 4,0. No se asigna nivel de confianza al intervalo ilustrativo.')

    f=Figure(23,'A reference check reveals drift','Una referencia revela deriva')
    f.table(['Check / Comprobación','µS/cm'],[['Reference / Referencia','100'],['Before / Antes','100'],['After / Después','105']],widths=[20,300],y=96)
    eq(f,['Difference / Diferencia = +5','100 × 5/100 = 5%'],y=262)
    f.footer('Investigate before applying a correction.','Investiga antes de aplicar corrección.')
    save(f,'Hypothetical check at specified reference conditions. A +5% discrepancy does not establish a universal correction or acceptance limit.','Comprobación hipotética en condiciones de referencia. Discrepancia +5% no establece corrección ni límite universal.')

    f=Figure(24,'Three different biological questions','Tres preguntas biológicas distintas')
    for i,(en,es,method,col) in enumerate([('Pigment signal','Señal de pigmento','Fluorometer / Fluorómetro',TEAL),('Organism identity','Identidad del organismo','Microscopy / Microscopía',BLUE),('Toxin concentration','Concentración de toxina','Targeted assay / Ensayo específico',GOLD)]):
        y=80+i*83;box(f,50,y,280,74,en,es,col);f.text(190,y+64,method,13,INK,anchor='middle')
    f.footer('One optical signal cannot answer all three.','Una señal óptica no responde las tres.')
    save(f,'Separate evidence categories: pigment response, taxonomic identification, and toxin analysis. The named tools are examples; microscopy may not resolve every species.','Pruebas separadas: respuesta de pigmento, identificación taxonómica y análisis de toxinas. Herramientas son ejemplos; microscopía puede no resolver toda especie.')

    f=Figure(25,'Surface water can hide low oxygen','Superficie puede ocultar oxígeno bajo')
    f.rect(145,95,200,222,'#103c4b',GRID)
    for y,en,es,v,col in [(129,'Surface','Superficie',7,TEAL),(205,'Middle','Intermedia',4,BLUE),(281,'Bottom','Fondo',1.5,RED)]:
        f.text(20,y-5,en,15,col);f.text(20,y+14,es,13,MUTED);f.rect(155,y-12,180*v/8,22,col,rx=0);f.text(155+180*v/8,y-19,str(v),18,col)
    f.text(250,333,'DO / OD (mg/L)',14,MUTED,anchor='middle')
    f.footer('7 − 1.5 = 5.5 mg/L vertical difference.','Diferencia vertical: 7 − 1,5 = 5,5 mg/L.')
    save(f,'Hypothetical depth zones with oxygen bar lengths proportional to concentration on a common zero-to-8 scale. Depth spacing is schematic.','Zonas hipotéticas con barras proporcionales de oxígeno en escala común cero a 8. Espaciado de profundidad esquemático.')

    f=Figure(26,'One pathway to oxygen depletion','Una vía de agotamiento de oxígeno')
    for i,(en,es,col) in enumerate([('Excess nutrients','Exceso de nutrientes',TEAL),('Algal growth','Crecimiento de algas',BLUE),('Decay and respiration','Descomposición y respiración',GOLD),('Oxygen consumed','Oxígeno consumido',RED)]):
        y=78+i*64;box(f,45,y,290,53,en,es,col)
        if i<3:f.line(190,y+53,190,y+64,MUTED)
    f.footer('A mechanism to test, not source proof.','Mecanismo que probar, no prueba de fuente.')
    save(f,'Conceptual causal sequence, not a timed forecast. The pathway does not imply that every bloom is toxic.','Secuencia causal conceptual, no pronóstico temporal. La vía no implica que toda proliferación sea tóxica.')

    f=Figure(27,'Evaluate a reduction in load','Evalúa una reducción de carga')
    f.bars([('Before','Antes',10,TEAL),('After','Después',6,BLUE)],maximum=10,y=105,unit='')
    f.text(190,252,'Load / Carga (kg/day / kg/día)',17,MUTED,anchor='middle')
    f.text(190,303,'(10 − 6)/10 × 100 = 40%',23,GOLD,anchor='middle')
    f.footer('A 4 kg/day reduction in this example.','Reducción de 4 kg/día en este ejemplo.')
    save(f,'Hypothetical comparable load estimates on a common zero-to-10 scale. This is not a reported program outcome.','Estimaciones hipotéticas comparables con escala común de cero a 10. No es resultado informado de programa.')

    f=Figure(28,'Compare changes with a reference','Compara cambios con una referencia')
    f.table(['Site / Sitio','Before','After'],[['Managed / Gestionado','3','5'],['Reference / Referencia','6','7']],widths=[20,245,310],y=97)
    f.text(270,207,'Antes / Después',13,MUTED,anchor='middle')
    eq(f,['(5 − 3) − (7 − 6)','= 1 mg/L'],y=260)
    f.footer('Difference in changes, not proof alone.','Diferencia de cambios, no prueba suficiente.')
    save(f,'Invented mean dissolved oxygen values in mg/L. A causal interpretation still requires suitable design, replication and uncertainty.','Medias inventadas de oxígeno disuelto en mg/L. Causalidad requiere diseño, repeticiones e incertidumbre adecuados.')

    f=Figure(29,'Compare compatible fractions','Compara fracciones compatibles')
    f.table(['Phosphorus / Fósforo','mg P/L'],[['Total / Total','0.12'],['Dissolved / Disuelto','0.07'],['Difference / Diferencia','0.05']],widths=[20,290],y=95)
    eq(f,['0.12 − 0.07 = 0.05'],y=278)
    f.footer('Same sample context and reporting basis.','Mismo contexto y base del informe.')
    save(f,'Hypothetical paired total phosphorus and total dissolved phosphorus. The difference estimates a particulate fraction only under compatible methods.','Fósforo total y disuelto total apareados hipotéticos. Diferencia estima fracción particulada solo con métodos compatibles.')

    f=Figure(30,'Below a limit is not a zero','Bajo un límite no equivale a cero')
    for i,(v,en,es,col) in enumerate([('<0.020','Below reporting limit','Bajo límite de informe',GOLD),('0.030','Quantified','Cuantificado',TEAL),('—','Missing sample','Muestra faltante',MUTED)]):
        y=105+i*77;f.text(20,y+13,v,23,col);f.text(146,y,en,15,col);f.text(146,y+23,es,13,MUTED)
    f.text(190,323,'Concentration / Concentración (mg/L)',15,MUTED,anchor='middle')
    f.footer('Keep the qualifier and limit type.','Conserva calificador y tipo de límite.')
    save(f,'Three distinct reporting states. The dash denotes missing information, not a measured zero; the less-than sign must be preserved.','Tres estados distintos. Guion indica información faltante, no cero; debe conservarse signo menor que.')

    f=Figure(31,'Share units, methods and questions','Comparte unidades, métodos y preguntas')
    box(f,25,95,145,87,'Class / Aula A','0.020 mg/L',TEAL);box(f,210,95,145,87,'Class / Aula B','20 µg/L',BLUE)
    eq(f,['0.020 × 1,000 = 20'],y=232)
    f.text(190,282,'Same analyte / Mismo analito',17,TEAL,anchor='middle')
    f.footer('Equal values do not make habitats equal.','Valores iguales no igualan hábitats.')
    save(f,'Invented classroom records on equivalent units for the same analyte. Methods and ecological context still need comparison.','Registros escolares inventados con unidades equivalentes del mismo analito. Métodos y contexto ecológico aún deben compararse.')

    f=Figure(32,'Show coverage and the gaps','Muestra cobertura y huecos')
    for i in range(96):
        row,col=divmod(i,16);color=TEAL if i<72 else GRID
        f.rect(30+col*20,98+row*25,16,18,color,rx=1)
    f.text(190,278,'72/96 × 100 = 75%',25,GOLD,anchor='middle')
    f.text(190,310,'15-minute slots / Intervalos de 15 min',15,MUTED,anchor='middle')
    f.footer('Missing intervals can hide real events.','Intervalos faltantes pueden ocultar eventos.')
    save(f,'Each cell is one scheduled interval, read left-to-right then downward. First 72 are valid; last 24 are missing in this hypothetical day.','Cada celda es intervalo programado, de izquierda a derecha y arriba abajo. Primeros 72 válidos; últimos 24 faltan en día hipotético.')
    assert len(out)==32
    return out
