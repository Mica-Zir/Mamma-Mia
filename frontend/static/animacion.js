// =========================================================
// ANIMACIÓN DE LA ESCENA DEL HORNO (GSAP + ScrollTrigger)
// =========================================================
(function () {
  // Si GSAP no cargó, o la persona pidió menos movimiento:
  // no hacemos nada y se queda el estado final (estático).
  if (!window.gsap || !window.ScrollTrigger) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  gsap.registerPlugin(ScrollTrigger);

  // 1) Las piezas de la escena
  const escena = document.querySelector(".escena");
  const escenario = document.querySelector(".escenario");
  const globito = document.querySelector(".globito");
  const horno = document.querySelector(".horno");
  const cruda = document.querySelector(".pizza-cruda");
  const lista = document.querySelector(".pizza-lista");
  const final = document.querySelector(".final");
  if (!(escena && escenario && globito && horno && cruda && lista && final)) return;

  // Prende el "modo animado" del CSS
  document.documentElement.classList.add("js-animado");

  // 2) Medidas: leemos las variables de CSS (--dx, --dy, --arco...) en píxeles.
  //    Así seguís ajustando todo desde el CSS (--pala-x, --boca-x, --pizza, etc.)
  function medir(variable) {
    const sonda = document.createElement("div");
    sonda.style.cssText = "position:absolute;visibility:hidden;margin-left:var(" + variable + ")";
    escenario.appendChild(sonda);
    const px = parseFloat(getComputedStyle(sonda).marginLeft);
    sonda.remove();
    return px;
  }

  const m = {};
  function calcular() {
    m.dx = medir("--dx");          // cuánto viaja la pizza hacia el costado
    m.dy = medir("--dy");          // cuánto viaja hacia abajo (negativo = sube)
    m.arco = medir("--arco");      // altura del arco
    m.rebote = medir("--rebote");  // altura del rebotito
    const css = getComputedStyle(escenario);
    m.esc = parseFloat(css.getPropertyValue("--esc-boca"));     // tamaño al llegar al horno
    m.giro = parseFloat(css.getPropertyValue("--giro-pala"));   // inclinación sobre la pala
  }
  calcular();
  // Si cambia el tamaño de la ventana, se vuelve a medir
  ScrollTrigger.addEventListener("refreshInit", calcular);

  // 3) Centrado de las piezas (antes lo hacía el CSS con "translate")
  gsap.set([cruda, lista], { xPercent: -50, yPercent: 50 });
  gsap.set(final, { xPercent: -50 });

  // 4) Camino en arco: t va de 0 (en la pala) a 1 (en la boca del horno)
  function enArco(t) {
    return {
      x: m.dx * t,
      y: m.dy * t - m.arco * 4 * t * (1 - t)   // la resta dibuja la curva
    };
  }

  // La pizza cruda: viaja, se achica y desaparece recién al llegar
  const c = { t: 0 };
  function dibujarCruda() {
    const p = enArco(c.t);
    gsap.set(cruda, {
      x: p.x,
      y: p.y,
      scale: 1 - (1 - m.esc) * c.t,
      rotation: m.giro * (1 - c.t),
      opacity: c.t < 0.9 ? 1 : (1 - c.t) / 0.1
    });
  }

  // La pizza lista: hace el camino al revés y al final rebota
  //   u de 0 a 0.8 → viaja de la boca a la pala
  //   u de 0.8 a 1 → aterriza con un rebotito
  const l = { u: 0 };
  function dibujarLista() {
    const u = l.u;
    const s = Math.min(u / 0.8, 1);
    const p = enArco(1 - s);
    const w = Math.max((u - 0.8) / 0.2, 0);
    gsap.set(lista, {
      x: p.x,
      y: p.y - m.rebote * 4 * w * (1 - w),
      scale: u < 0.8 ? m.esc + (1.12 - m.esc) * s : 1.12 - 0.12 * w,
      rotation: m.giro * s,
      opacity: u < 0.05 ? u / 0.05 : 1
    });
  }

  // Fuego del horno: sombra amarilla (queso) y naranja (brasa)
  function fuego(px, color, opacidad) {
    return "drop-shadow(0 0 " + px + "px rgba(" + color + "," + opacidad + "))";
  }
  const QUESO = "242,179,61";
  const BRASA = "217,83,30";

  // Estado inicial (el de arriba de todo)
  dibujarCruda();
  dibujarLista();

  // 5) La línea de tiempo.
  //    Duración total = 100, así cada número es un PORCENTAJE del scroll.
  const tl = gsap.timeline({
    defaults: { ease: "none" },
    scrollTrigger: {
      trigger: escena,
      start: function () { return "top " + medir("--alto-barra") + "px"; },
      end: "bottom bottom",
      scrub: 1          // 1 = el movimiento "alcanza" al scroll con suavidad
    }
  });

  // 0% a 20%: se ve Mamma con la pizza cruda y el globito.
  //           El globito se va recién entre el 14% y el 20%.
  tl.fromTo(globito, { opacity: 1, y: 0 }, { opacity: 0, y: -20, duration: 6 }, 14);

  // 20% a 50%: la pizza viaja de la pala a la boca del horno
  tl.to(c, { t: 1, duration: 30, ease: "power1.inOut", onUpdate: dibujarCruda }, 20);

  // 50% a 70%: el horno cocina (el fuego brilla y pulsa)
  tl.fromTo(horno, { filter: fuego(6, QUESO, 0.4) }, { filter: fuego(30, QUESO, 1), duration: 4 }, 50)
    .to(horno, { filter: fuego(16, BRASA, 1), duration: 4 })
    .to(horno, { filter: fuego(36, QUESO, 1), duration: 4 })
    .to(horno, { filter: fuego(20, BRASA, 1), duration: 4 })
    .to(horno, { filter: fuego(28, QUESO, 1), duration: 4 });

  // 70% a 100%: la pizza lista sale y vuelve a la pala de Mamma
  tl.to(l, { u: 1, duration: 30, onUpdate: dibujarLista }, 70);

  // 90% a 98%: aparecen el título y el botón
  tl.fromTo(final, { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 8 }, 90);

  // Relleno para que la línea de tiempo dure exactamente 100
  tl.to({}, { duration: 2 }, 98);

  // Cuando terminan de cargar las imágenes, se recalcula todo
  window.addEventListener("load", function () { ScrollTrigger.refresh(); });
})();
