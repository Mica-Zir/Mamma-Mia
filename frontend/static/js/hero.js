/* =====================================================================
   hero.js — Hero de Mamma Mia con GSAP (una sola línea de tiempo con scroll)

   La página se "clava" (pin) durante 150% de la altura de la pantalla y,
   mientras scrolleás, una timeline va de 0 a 100 (cada número = 1% del recorrido).
   Si GSAP no carga, o la persona tiene "reducir movimiento", no hace nada
   y la página queda estática (se ve igual de bien).
   ===================================================================== */
(() => {
  "use strict";

  /* ---------- 0. ¿Hay que animar? ---------- */
  const sinMovimiento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const hayGsap = window.gsap && window.ScrollTrigger && window.MorphSVGPlugin && window.SplitText;
  if (sinMovimiento || !hayGsap) return;

  gsap.registerPlugin(ScrollTrigger, MorphSVGPlugin, SplitText);
  ScrollTrigger.config({ ignoreMobileResize: true });   // en el celu, la barra del navegador no dispara recálculos

  const raiz = document.documentElement;
  raiz.classList.add("js-animado");                      // activa en el CSS el "modo animado"

  /* ---------- 1. AYUDANTES ---------- */
  const $ = (sel, el = document) => el.querySelector(sel);
  const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];
  const color = (variable) => getComputedStyle(raiz).getPropertyValue(variable).trim();
  const transparente = (hex) => `rgba(${gsap.utils.splitColor(hex).slice(0, 3).join(",")},0)`;

  // posición de un elemento dentro del hero, SIN contar transformaciones ni el scroll
  function posicionEn(el, contenedor) {
    let x = 0, y = 0;
    while (el && el !== contenedor) { x += el.offsetLeft; y += el.offsetTop; el = el.offsetParent; }
    return { x, y };
  }

  // Esperamos a que carguen las fuentes: las medidas dependen del tamaño real de las letras
  document.fonts.ready.then(iniciar);

  function iniciar() {
    /* ---------- 2. ELEMENTOS ---------- */
    const hero = $(".hero");
    const caja = $(".hero-titulo-caja");          // caja fija: la usamos para medir
    const titulo = $(".hero-titulo");             // el título gigante (este es el que se mueve)
    const linea = $(".hero-linea");               // placeholder de la línea
    const sub = $(".hero-sub");
    const bajar = $(".hero-bajar");
    const barraFondo = $(".barra-fondo");
    const logo = $(".barra .logo");
    const itemsBarra = $$(".barra nav a, .barra .btn");
    const casa = $(".porcion-casa");              // la porción "de verdad", arriba de La carta

    // El clon que vuela: copiamos la porción de la carta a una capa fija sobre toda la página
    const vuelo = document.createElement("div");
    vuelo.className = "vuelo";
    vuelo.setAttribute("aria-hidden", "true");
    const svg = casa.cloneNode(true);
    svg.classList.remove("porcion-casa");
    ["role", "aria-label"].forEach((a) => svg.removeAttribute(a));
    vuelo.appendChild(svg);
    document.body.appendChild(vuelo);

    const masa = $(".p-masa", svg);
    const salsa = $(".p-salsa", svg);
    const queso = $(".p-queso", svg);
    const pepes = $$(".pep", svg);
    const hojas = $$(".hoja", svg);
    const formaPorcion = masa.getAttribute("d");  // el dibujo final de la porción
    // La "línea" tiene la misma estructura de puntos que la porción, pero aplastada en y = 50
    const formaLinea = "M20 50 C20 50 20 50 20 50 L380 50 C380 50 380 50 380 50 L200 50 Z";
    masa.setAttribute("d", formaLinea);

    /* ---------- 3. MEDIDAS (se recalculan solas si cambia el tamaño de la ventana) ---------- */
    const alto = () => hero.offsetHeight;
    const recorrido = () => alto() * 1.5;         // ← cuánto dura el pin: 1.5 = 150% de la pantalla

    // Título → logo de la barra
    function medidasTitulo() {
      const n = posicionEn(caja, hero);
      const l = logo.getBoundingClientRect();
      const s = l.width / caja.offsetWidth;                          // cuánto hay que achicarlo
      return {
        s,
        x: l.left - n.x,
        y: l.top + l.height / 2 - (caja.offsetHeight * s) / 2 - n.y, // alineado por el centro vertical
      };
    }

    // Línea → porción → destino final
    function medidasPorcion() {
      const W = hero.clientWidth, H = alto();
      const p = posicionEn(linea, hero);
      const anchoLinea = linea.offsetWidth;
      const Wf = anchoLinea / 0.9;                // la línea ocupa el 90% del ancho del SVG (x=20 a x=380 sobre 400)
      const k = Wf / 400;                         // píxeles por unidad del SVG
      vuelo.style.width = Wf + "px";

      const sForma = Math.min(1, (0.5 * H) / (440 * k));    // al armarse mide como mucho 50% de la pantalla
      const dest = casa.getBoundingClientRect();            // dónde va a quedar la porción de la carta
      return {
        k,
        x0: p.x + anchoLinea / 2 - 200 * k, y0: p.y + linea.offsetHeight / 2 - 50 * k,   // arranca sobre la línea
        sF: sForma,
        xF: W / 2 - 200 * k * sForma, yF: H * 0.5 - 230 * k * sForma,                    // se arma en el centro
        sE: dest.width / Wf,
        xE: dest.left, yE: dest.top + window.scrollY - recorrido(),                      // aterriza arriba de "La carta"
      };
    }

    /* ---------- 4. LA LÍNEA DE TIEMPO ---------- */
    const tl = gsap.timeline({
      defaults: { ease: "none" },
      scrollTrigger: {
        trigger: hero,
        start: "top top",
        end: () => "+=" + recorrido(),
        pin: true,                 // clava el hero mientras dura la animación
        scrub: 0.5,                  // sigue al scroll con medio segundo de "suavidad"
        anticipatePin: 1,
        invalidateOnRefresh: true, // si cambia el tamaño de pantalla, recalcula las medidas
        // RELEVO SEGURO: la animación va un poquito atrás del scroll. Si alguien scrollea rápido y se pasa
        // del final, la porción que vuela aterrizaría en un lugar viejo. Por eso, apenas se sale del pin,
        // la que vuela se esconde y queda la de la carta, que es parte normal de la página y scrollea con ella.
        onLeave: () => { gsap.set(vuelo, { autoAlpha: 0 }); gsap.set(casa, { autoAlpha: 1 }); },
        onEnterBack: () => { gsap.set(vuelo, { autoAlpha: 1 }); gsap.set(casa, { autoAlpha: 0 }); },
      },
    });

    // PASO 1 (0–6): se va "Bajá a la carta"
    tl.to(bajar, { autoAlpha: 0, duration: 6 }, 0);

    // PASO 2 (0–38): el título se achica y sube hasta el logo de la barra
    tl.to(titulo, {
      x: () => medidasTitulo().x,
      y: () => medidasTitulo().y,
      scale: () => medidasTitulo().s,
      transformOrigin: "0 0",
      ease: "power2.inOut",
      duration: 38,
    }, 0);
    tl.to(sub, { autoAlpha: 0, y: -14, duration: 10 }, 22);                      // el subtítulo se despide
    tl.fromTo(barraFondo, { autoAlpha: 0 }, { autoAlpha: 1, duration: 10 }, 28); // aparece la barra
    tl.fromTo(itemsBarra, { autoAlpha: 0, y: -14 },
      { autoAlpha: 1, y: 0, duration: 8, stagger: 3, ease: "power2.out" }, 34);  // links y botón, en escalera
    tl.set(logo, { autoAlpha: 1 }, 38);       // relevo: el logo real toma el lugar...
    tl.set(titulo, { autoAlpha: 0 }, 38);     // ...y el título gigante desaparece

    // PASO 3 (34–70): la línea se transforma en una porción
    tl.fromTo(vuelo,
      { x: () => medidasPorcion().x0, y: () => medidasPorcion().y0, scale: 1 },
      { x: () => medidasPorcion().xF, y: () => medidasPorcion().yF, scale: () => medidasPorcion().sF,
        ease: "power2.inOut", duration: 16 }, 34);
    tl.fromTo(masa,
      { fill: transparente(color("--masa")), stroke: color("--crema"), strokeWidth: () => 2 / medidasPorcion().k },
      { fill: color("--masa"), stroke: color("--masa"), strokeWidth: 14, ease: "power1.inOut", duration: 14 }, 34);
    tl.to(masa, { morphSVG: { shape: formaPorcion }, ease: "power2.inOut", duration: 14 }, 34);   // línea → porción

    tl.fromTo(salsa, { autoAlpha: 0, scale: 0.6, transformOrigin: "50% 0%" },
      { autoAlpha: 1, scale: 1, ease: "back.out(1.4)", duration: 5 }, 46);                        // asoma la salsa
    tl.fromTo(queso, { autoAlpha: 0, scaleY: 0.3, transformOrigin: "50% 0%" },
      { autoAlpha: 1, scaleY: 1, ease: "power2.out", duration: 5 }, 49);                          // cae el queso
    pepes.forEach((p, i) => tl.fromTo(p,                                                          // rodajas, una por una
      { y: -170, autoAlpha: 0, rotation: -30, transformOrigin: "50% 50%" },
      { y: 0, autoAlpha: 1, rotation: 0, ease: "power2.in", duration: 5 }, 53 + i * 2.2));
    hojas.forEach((h, i) => tl.fromTo(h,                                                          // y las hojas de albahaca
      { y: -190, autoAlpha: 0, rotation: i ? 50 : -50, transformOrigin: "50% 50%" },
      { y: 0, autoAlpha: 1, rotation: 0, ease: "power2.in", duration: 5 }, 62 + i * 3));

    // PASO 4 (74–100): la porción cae a "La carta" y el fondo pasa de verde a crema
    tl.to(vuelo, {
      x: () => medidasPorcion().xE, y: () => medidasPorcion().yE, scale: () => medidasPorcion().sE,
      ease: "power2.inOut", duration: 26,
    }, 74);
    tl.to(hero, { backgroundColor: color("--crema"), duration: 22 }, 74);
    tl.set(casa, { autoAlpha: 1 }, 100);      // relevo final: la porción de la carta aparece...
    tl.set(vuelo, { autoAlpha: 0 }, 100);     // ...y la que volaba se esconde (están en el mismo lugar)

    /* ---------- 5. EXTRA: el subtítulo entra letra por letra al cargar (no depende del scroll) ---------- */
    const letras = SplitText.create(sub, { type: "words,chars" });
    gsap.from(letras.chars, { autoAlpha: 0, y: 14, duration: 0.5, stagger: 0.025, ease: "power2.out", delay: 0.2 });

    /* ---------- 6. ANCLAS ---------- */
    // Si entran con /#carta, el pin agrega espacio y la posición queda corrida: la corregimos.
    const irAlHash = () => {
      const destino = location.hash.length > 1 && document.querySelector(location.hash);
      if (destino) window.scrollTo(0, destino.getBoundingClientRect().top + window.scrollY - $(".barra").offsetHeight);
    };
    window.addEventListener("load", () => { ScrollTrigger.refresh(); irAlHash(); });
    if (document.readyState === "complete") { ScrollTrigger.refresh(); irAlHash(); }
  }
})();
