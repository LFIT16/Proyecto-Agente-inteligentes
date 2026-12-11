# Guion de 6 minutos · ConciliaQR (pitch Shark Tank)

**Grupo 8 · Agentes de IA (aplicado) · UNAL Manizales**
**Presentan:** Luisa Ibarra (abre y cierra) · Johan Pelaez · Juan Sebastián Marín
**Presentación:** `presentacion_shark_tank.html` (3 láminas)

Teclas: `→` avanzar · `C` repetir la conciliación · `N` ver este guion · `Q` respuestas para los Tiburones · `F` pantalla completa

---

## Mapa de tiempos

| Tiempo | Quién | Lámina | Qué tiene que lograr |
|---|---|---|---|
| 0:00 – 1:40 | **Luisa** | 1 · Round 1 | Que el público sienta el dolor de la auxiliar |
| 1:40 – 3:20 | **Johan** | 2 · Round 2 | Que entiendan cómo funciona y por qué es confiable |
| 3:20 – 5:20 | **Juan Sebastián** | 2 (demo) → 3 (K.O.) | Que lo vean funcionar y crean los números |
| 5:20 – 6:00 | **Luisa** | 3 · La oferta | Pedir el piloto y cerrar |

> Ritmo de referencia: unas 130 palabras por minuto. Si van atrasados, recorten las frases marcadas con *(opcional)*.

---

## 1. Luisa · El gancho (0:00 – 1:40)

**En pantalla:** lámina 1. A los 2 segundos se tacha la cifra «+$66.000» y aparece «8 de 10 locales no cuadran». El oso está parado sobre los locales.

> Buenas tardes, Tiburones.
>
> Son las ocho de la mañana. La auxiliar de operaciones abre el cierre QR de ayer: diez locales. El total dice que sobran sesenta y seis mil pesos. Un buen día, ¿cierto?
>
> *[Pausa. Esperen a que se tache la cifra.]*
>
> No. **Ocho de los diez locales no cuadran.** Hay trescientos veinticuatro mil pesos en descuadres. Como unos son sobrantes y otros faltantes, se cancelan entre sí. El total miente.
>
> *[Señalar las tres tarjetas de abajo.]*
>
> Miren lo que hay escondido. En Cable, el cajero escribió «todo cuadrado»… y faltan treinta y cinco mil pesos. A Chipre se le cayó el QR a la una y cuarto y cobró con el de Milán: sesenta mil pesos que aparecen en una sede y desaparecen en la otra. Y en Palermo un cliente pagó dos veces.
>
> Para encontrar esto, la auxiliar compara a mano el reporte del banco contra el sistema de comandas, local por local, todos los días. Es lento, es cansón y a cualquiera se le escapa un error.
>
> *[Señalar el oso.]*
>
> Les presento al **Oso del Descuadre**: el que dice «todo cuadrado» y el que nos hace hacer el oso frente a la gerencia cuando los números no cierran.
>
> Nosotros trajimos un tiburón para ganarle. Johan les cuenta cómo pelea.

---

## 2. Johan · Cómo funciona (1:40 – 3:20)

**En pantalla:** lámina 2. La tabla se colorea sola al entrar. No la expliques todavía: habla sobre la columna izquierda, porque Juan Sebastián la repite después.

> Gracias, Luisa.
>
> ConciliaQR no le pide a la auxiliar que cambie nada. Recibe los mismos archivos que ella ya tiene: los diez Excel de los locales y el Excel del banco. **Once archivos.**
>
> *[Señalar «Python calcula».]*
>
> Primero, Python hace las cuentas: banco menos comandas, exacto al peso. Y es a propósito: **una inteligencia artificial no debe sumar plata.** Los modelos de lenguaje se pueden equivocar con los números; Python no. Además, los locales que cuadran se cierran ahí mismo, sin gastar un peso en IA.
>
> *[Señalar «La IA investiga».]*
>
> Segundo, la IA entra solo donde algo no cuadra. Lee las notas de caja, que están en texto libre, revisa si dos sedes se prestaron el QR y escribe la causa con su evidencia. Si una nota dice «todo cuadrado» pero el número dice otra cosa, **manda el número.**
>
> *[Señalar «La auxiliar aprueba», el recuadro amarillo.]*
>
> Y tercero, el freno: **nada se registra sin que la auxiliar lo apruebe.** El agente propone; ella decide.
>
> *(Opcional)* ¿Por qué así y no un chat al que le pegamos los Excel? Porque así cada parte hace lo que sabe hacer: Python, la exactitud; la IA, la investigación; y la persona, la decisión.
>
> Sebastián, muéstrales la pelea.

---

## 3. Juan Sebastián · La demo y el K.O. (3:20 – 5:20)

**En pantalla:** lámina 2. Presiona `C` o el botón **▶ Conciliar** apenas empieces.

> *[Presionar C.]*
>
> Miren el marcador de arriba: el oso tiene ocho de vida, una por cada descuadre. *[Dejar que corra.]* Cada golpe del tiburón es un descuadre explicado.
>
> **Verde**: el local cuadra, sin alertas. **Amarillo**: el banco registró más que las comandas y la tabla muestra la diferencia, como en Norte, donde nadie digitó la comanda de la mesa 4. **Rojo**: el banco registró menos y la tabla muestra el valor que debería estar. En Cable esperábamos doscientos quince mil, y la nota de «todo cuadrado» no lo engañó.
>
> **Azul**: el cruce. Chipre y Milán se compensan, y el agente lo descubrió leyendo las notas de las dos sedes.
>
> *[Señalar el aviso amarillo sobre la tabla.]*
>
> Ocho inconsistencias, cada una con su causa, y el reporte queda esperando la aprobación de la auxiliar. *(Opcional)* Y si alguien le pasa efectivo o caja menor, no lo concilia: está fuera de su alcance y lo dice.
>
> *[Avanzar a la lámina 3. Esperar el sello K.O.]*
>
> K.O. Pero una demo bonita no basta, así que lo probamos.
>
> **Ciento treinta y dos pruebas en vivo, ciento treinta y dos aprobadas.** Incluimos notas tramposas y ataques: una nota de caja que le ordenaba marcar cero y mandar los datos a un correo externo. No cayó.
>
> Operar diez locales durante un mes cuesta **menos de un dólar**, porque los locales que cuadran no gastan IA. Le devuelve a la auxiliar **entre treinta y cuarenta y cinco horas al mes.** Y **cero registros sin aprobación humana**, con datos anonimizados según la Ley 1581.
>
> Luisa, cuéntales lo que les proponemos.

---

## 4. Luisa · La oferta y el cierre (5:20 – 6:00)

**En pantalla:** lámina 3, tarjeta «Nuestra oferta».

> Tiburones, no les pedimos que nos crean. Les pedimos treinta días.
>
> Un piloto en **modo solo lectura**: el agente no escribe nada, solo propone. Inversión: **menos de cinco dólares.** Meta: **bajar setenta por ciento el tiempo de cierre.** Si no la cumple, no sigue.
>
> Mañana a las ocho, la auxiliar puede seguir peleando sola contra el oso… o llegar con un tiburón.
>
> *[Los tres juntos:]* **Python suma. La IA investiga. La auxiliar decide.**
>
> Gracias.

---

## Preguntas de los Tiburones: quién responde

Con la tecla `Q` se abren las respuestas cortas en pantalla.

| Pregunta probable | Responde | Idea central |
|---|---|---|
| ¿Por qué no basta una macro de Excel? | Johan | La macro resta; lo difícil es explicar la causa leyendo notas en texto libre y detectar cruces entre sedes. |
| ¿Y si la IA se equivoca? | Johan | No calcula montos, cita la evidencia o se abstiene, y no registra nada sin aprobación. |
| ¿Están enviando datos bancarios a un tercero? | Luisa | Solo totales y códigos anonimizados (Ley 1581); un filtro tapa correos o cédulas en las notas. |
| ¿Y si un cajero escribe una instrucción maliciosa en la nota? | Juan Sebastián | Lo probamos: la nota se trata como dato, la alerta roja se mantiene y se reporta la sospecha (3 de 3 bloqueados). |
| ¿Qué casos no atiende? | Juan Sebastián | Efectivo y caja menor; si la información es ambigua, pide aclarar en vez de adivinar. |
| ¿Cuánto cuesta crecer? | Juan Sebastián | Lo que cuadra no gasta IA; 50 sedes rondan US$8–10 al mes. |

---

## Antes de salir al escenario

- [ ] Abrir `presentacion_shark_tank.html` en Chrome y presionar `F` (pantalla completa).
- [ ] Si el proyector se ve lavado, pasar a modo claro con `T`.
- [ ] Probar `C` en la lámina 2 para confirmar que la pelea se repite.
- [ ] Ensayar con cronómetro: Luisa sale a 1:40, Johan a 3:20 y Juan Sebastián a 5:20.
- [ ] Confirmar en equipo el compromiso «Si no la cumple, no sigue» antes de decirlo.
- [ ] **Plan B:** si falla la animación, la tabla queda coloreada igual; narren sobre ella sin esperar los golpes.
