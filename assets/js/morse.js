/* Traducteur morse de brainboiled.com. Tables et règles reprises de MorseTree (lib/morse). Rien n'est envoyé. */
(function () {
  "use strict";
  var M = {"digits":{"1":".----","2":"..---","3":"...--","4":"....-","5":".....","6":"-....","7":"--...","8":"---..","9":"----.","0":"-----"},"punct":{".":".-.-.-",",":"--..--","?":"..--..","'":".----.","!":"-.-.--","/":"-..-.","(":"-.--.",")":"-.--.-","&":".-...",":":"---...",";":"-.-.-.","=":"-...-","+":".-.-.","-":"-....-","_":"..--.-","\"":".-..-.","$":"...-..-","@":".--.-."},"fold":{"À":"A","Â":"A","Ä":"A","Á":"A","Ã":"A","Å":"A","Ç":"C","É":"E","È":"E","Ê":"E","Ë":"E","Î":"I","Ï":"I","Í":"I","Ì":"I","Ñ":"N","Ô":"O","Ö":"O","Ó":"O","Ò":"O","Õ":"O","Ù":"U","Û":"U","Ü":"U","Ú":"U","Ÿ":"Y","Ý":"Y","Œ":"OE","Æ":"AE","ß":"SS","’":"'","‘":"'","“":"\"","”":"\"","«":"\"","»":"\"","–":"-","—":"-","…":"..."},"fold2":{"Ё":"Е","Ά":"Α","Έ":"Ε","Ή":"Η","Ί":"Ι","Ό":"Ο","Ύ":"Υ","Ώ":"Ω","Ϊ":"Ι","Ϋ":"Υ"},"small":{"ァ":"ア","ィ":"イ","ゥ":"ウ","ェ":"エ","ォ":"オ","ッ":"ツ","ャ":"ヤ","ュ":"ユ","ョ":"ヨ","ヮ":"ワ","ヵ":"カ","ヶ":"ケ"},"alph":{"latin":{"A":".-","B":"-...","C":"-.-.","D":"-..","E":".","F":"..-.","G":"--.","H":"....","I":"..","J":".---","K":"-.-","L":".-..","M":"--","N":"-.","O":"---","P":".--.","Q":"--.-","R":".-.","S":"...","T":"-","U":"..-","V":"...-","W":".--","X":"-..-","Y":"-.--","Z":"--.."},"latinExtended":{"A":".-","B":"-...","C":"-.-.","D":"-..","E":".","F":"..-.","G":"--.","H":"....","I":"..","J":".---","K":"-.-","L":".-..","M":"--","N":"-.","O":"---","P":".--.","Q":"--.-","R":".-.","S":"...","T":"-","U":"..-","V":"...-","W":".--","X":"-..-","Y":"-.--","Z":"--..","Ä":".-.-","Ö":"---.","Ü":"..--","CH":"----","É":"..-..","È":".-..-","À":".--.-","Ç":"-.-..","Ñ":"--.--"},"cyrillic":{"А":".-","Б":"-...","В":".--","Г":"--.","Д":"-..","Е":".","Ж":"...-","З":"--..","И":"..","Й":".---","К":"-.-","Л":".-..","М":"--","Н":"-.","О":"---","П":".--.","Р":".-.","С":"...","Т":"-","У":"..-","Ф":"..-.","Х":"....","Ц":"-.-.","Ч":"---.","Ш":"----","Щ":"--.-","Ъ":"--.--","Ы":"-.--","Ь":"-..-","Э":"..-..","Ю":"..--","Я":".-.-"},"greek":{"Α":".-","Β":"-...","Γ":"--.","Δ":"-..","Ε":".","Ζ":"--..","Η":"....","Θ":"-.-.","Ι":"..","Κ":"-.-","Λ":".-..","Μ":"--","Ν":"-.","Ξ":"-..-","Ο":"---","Π":".--.","Ρ":".-.","Σ":"...","Τ":"-","Υ":"-.--","Φ":"..-.","Χ":"----","Ψ":"--.-","Ω":".--"},"japanese":{"イ":".-","ロ":".-.-","ハ":"-...","ニ":"-.-.","ホ":"-..","ヘ":".","ト":"..-..","チ":"..-.","リ":"--.","ヌ":"....","ル":"-.--.","ヲ":".---","ワ":"-.-","カ":".-..","ヨ":"--","タ":"-.","レ":"---","ソ":"---.","ツ":".--.","ネ":"--.-","ナ":".-.","ラ":"...","ム":"-","ウ":"..-","ヰ":".-..-","ノ":"..--","オ":".-...","ク":"...-","ヤ":".--","マ":"-..-","ケ":"-.--","フ":"--..","コ":"----","エ":"-.---","テ":".-.--","ア":"--.--","サ":"-.-.-","キ":"-.-..","ユ":"-..--","メ":"-...-","ミ":"..-.-","シ":"--.-.","ヱ":".--..","ヒ":"--..-","モ":"-..-.","セ":".---.","ス":"---.-","ン":".-.-.","゛":"..","゜":"..--.","ー":".--.-","、":".-.-.-","。":".-.-.."}},"alias":{"Æ":".-.-","Ø":"---.","Å":".--.-"}};
  var ORDER = ["latin", "latinExtended", "cyrillic", "greek", "japanese"];
  function map(a) { var o = {}; [a === "latinExtended" ? M.alias : {}, M.alph[a], M.digits, M.punct].forEach(function (x) { Object.assign(o, x); }); return o; }
  function rev(a) { var o = {}; [M.punct, M.digits, M.alph[a]].forEach(function (x) { for (var k in x) o[x[k]] = k; }); return o; }
  var ENC = {}, DEC = {}; ORDER.forEach(function (a) { ENC[a] = map(a); DEC[a] = rev(a); });
  function kana(ch) {
    var c = ch.codePointAt(0);
    if (c === 0x3099) return "゛"; if (c === 0x309A) return "゜";
    if (c >= 0x3041 && c <= 0x3096) c += 0x60;
    if (c < 0x30A1 || c > 0x30FC) return null;
    var k = String.fromCodePoint(c); k = M.small[k] || k;
    if (k === "ヴ") return "ウ゛";
    if ("ガギグゲゴザジズゼゾダヂヅデドバビブベボ".indexOf(k) >= 0) return String.fromCodePoint(k.codePointAt(0) - 1) + "゛";
    if ("パピプペポ".indexOf(k) >= 0) return String.fromCodePoint(k.codePointAt(0) - 2) + "゜";
    return k;
  }
  function code(ch, a) {                       // un caractère -> liste de codes
    var up = ch.toUpperCase(); if (ENC[a][up]) return [ENC[a][up]];
    var out = [];
    Array.from(up).forEach(function (c) {
      if (ENC[a][c]) { out.push(ENC[a][c]); return; }
      Array.from(M.fold2[c] || kana(c) || M.fold[c] || c).forEach(function (r) {
        var v = ENC[a][r]; for (var i = 0; !v && i < ORDER.length; i++) v = ENC[ORDER[i]][r];
        if (v) out.push(v);
      });
    });
    return out;
  }
  function encode(t, a) {
    return t.normalize("NFC").split(/[\s\u3000]+/).map(function (w) {
      return Array.from(w).reduce(function (o, c) { return o.concat(code(c, a)); }, []).join(" ");
    }).filter(Boolean).join(" / ");
  }
  function clean(m) { return m.replace(/…/g, "...").replace(/[·•∙‧・*●]/g, ".").replace(/[–—−‒_ー―]/g, "-").replace(/[|\n]+| {3,}/g, " / ").replace(/[^.\-\/ ]/g, " "); }
  function decode(m, a) {
    return clean(m).split("/").map(function (w) {
      return w.trim().split(/\s+/).filter(Boolean).map(function (c) { return DEC[a][c] || (c === "...---..." ? "SOS" : "?"); }).join("");
    }).filter(Boolean).join(" ");
  }
  if (typeof document === "undefined") { module.exports = { encode: encode, decode: decode }; return; }

  var $ = function (i) { return document.getElementById(i); }, root = $("morse"), T = $("mt"), C = $("mm"), A = $("malph"), S = $("msp"), F = $("mto");
  var label = $("mplay").textContent, ctx, playing = null;
  function fromText() { stop(); C.value = encode(T.value, A.value); }
  function fromMorse() { stop(); T.value = decode(C.value, A.value); }
  T.addEventListener("input", fromText); C.addEventListener("input", fromMorse);
  var last = T; T.addEventListener("focus", function () { last = T; }); C.addEventListener("focus", function () { last = C; });
  A.addEventListener("change", function () { last === C ? fromMorse() : fromText(); });
  S.addEventListener("input", function () { $("mspo").value = S.value; stop(); }); F.addEventListener("input", function () { $("mtoo").value = F.value; stop(); });

  function plan(m) {                           // [début, durée, signe, n° du caractère]
    var u = 1.2 / S.value, t = 0, out = [], n = 0;
    clean(m).trim().split("/").forEach(function (w, i) {
      if (i) t += 4 * u;
      w.trim().split(/\s+/).filter(Boolean).forEach(function (c) {
        Array.from(c).forEach(function (s) { var d = s === "." ? u : 3 * u; out.push([t, d, s, c]); t += d + u; });
        t += 2 * u; n++;
      });
    });
    return out;
  }
  function audio() { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === "suspended") ctx.resume(); return ctx; }
  function tone(ac, dest) { var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = +F.value; g.gain.value = 0; o.connect(g); g.connect(dest); return [o, g]; }
  function shape(g, t0, p) { p.forEach(function (e) { var a = t0 + e[0], b = a + e[1]; g.gain.setValueAtTime(0, a); g.gain.linearRampToValueAtTime(.5, a + .005); g.gain.setValueAtTime(.5, b - .005); g.gain.linearRampToValueAtTime(0, b); }); }
  function led(s) { $("mled").className = "mled" + (s === "." ? " pt" : s === "-" ? " tr" : ""); }
  function stop() { if (!playing) return; try { playing.o.stop(); } catch (e) {} cancelAnimationFrame(playing.r); playing = null; led(); $("mnow").textContent = ""; $("mplay").textContent = label; }
  function play(m) {
    stop(); var p = plan(m); if (!p.length) return;
    var ac = audio(), x = tone(ac, ac.destination), t0 = ac.currentTime + .08, end = p[p.length - 1], total = end[0] + end[1];
    shape(x[1], t0, p); x[0].start(); x[0].stop(t0 + total + .05);
    var me = playing = { o: x[0], r: 0 }; $("mplay").textContent = root.dataset.stop;
    (function tick() {
      if (playing !== me) return;
      var t = ac.currentTime - t0, cur = null, now = "";
      for (var i = 0; i < p.length && p[i][0] <= t; i++) { now = p[i][3]; if (t < p[i][0] + p[i][1]) cur = p[i][2]; }
      led(cur); $("mnow").textContent = now ? (DEC[A.value][now] || "") : "";
      if (t > total + .1) { stop(); return; }
      me.r = requestAnimationFrame(tick);
    })();
  }
  $("mplay").addEventListener("click", function () { playing ? stop() : play(C.value); });
  document.querySelectorAll(".mc").forEach(function (b) { b.addEventListener("click", function () { play(b.dataset.code); }); });
  $("mclear").addEventListener("click", function () { stop(); T.value = C.value = ""; T.focus(); });

  function flash(b) { var o = b.textContent; b.textContent = root.dataset.copied; b.disabled = true; setTimeout(function () { b.textContent = o; b.disabled = false; }, 1400); }
  function copy(t, b) { navigator.clipboard.writeText(t).then(function () { flash(b); }, function () {}); }
  $("mcopy").addEventListener("click", function () { if (C.value) copy(C.value, this); });
  $("mshare").addEventListener("click", function () {   // le message voyage après le # : il n'arrive jamais au serveur
    if (!T.value) return; var u = location.origin + location.pathname + "#t=" + encodeURIComponent(T.value) + (A.value !== "latin" ? "&a=" + A.value : ""), b = this;
    if (navigator.share) navigator.share({ title: document.title, text: C.value, url: u }).catch(function () {}); else copy(u, b);
  });
  $("mwav").addEventListener("click", function () {
    var p = plan(C.value); if (!p.length) return; var e = p[p.length - 1], sr = 22050, n = Math.min(sr * 600, Math.ceil((e[0] + e[1] + .3) * sr)), v = new DataView(new ArrayBuffer(44 + 2 * n));
    function s(o, x) { for (var i = 0; i < x.length; i++) v.setUint8(o + i, x.charCodeAt(i)); }
    s(0, "RIFF"); v.setUint32(4, 36 + 2 * n, true); s(8, "WAVEfmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, sr, true); v.setUint32(28, 2 * sr, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, "data"); v.setUint32(40, 2 * n, true);
    p.forEach(function (x) { var a = Math.round((x[0] + .1) * sr), l = Math.round(x[1] * sr), r = .005 * sr; for (var i = 0; i < l && a + i < n; i++) v.setInt16(44 + 2 * (a + i), Math.sin(2 * Math.PI * F.value * i / sr) * 16000 * Math.min(1, i / r, (l - i) / r), true); });
    var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([v.buffer], { type: "audio/wav" })); a.download = "morse.wav"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 5000);
  });

  // manipulateur : la durée de l'appui donne le point ou le trait, la pause sépare lettres et mots
  var K = $("mkey"), down = 0, kt, kn, g1, g2;
  function press(e) {
    if (down || (e.type === "keydown" && (e.repeat || (e.key !== " " && e.key !== "Enter")))) return; e.preventDefault(); stop(); clearTimeout(g1); clearTimeout(g2);
    down = performance.now(); K.classList.add("on"); var ac = audio(); kt = tone(ac, ac.destination); kt[1].gain.linearRampToValueAtTime(.5, ac.currentTime + .005); kt[0].start();
  }
  function release(e) {
    if (!down || (e.type === "keyup" && e.key !== " " && e.key !== "Enter")) return; var d = performance.now() - down; down = 0; K.classList.remove("on");
    kt[1].gain.cancelScheduledValues(ctx.currentTime); kt[1].gain.setTargetAtTime(0, ctx.currentTime, .004); kt[0].stop(ctx.currentTime + .05);
    C.value += d < 200 ? "." : "-"; last = C; T.value = decode(C.value, A.value); led(d < 200 ? "." : "-"); setTimeout(function () { if (!down && !playing) led(); }, 120);
    g1 = setTimeout(function () { C.value += " "; }, 600); g2 = setTimeout(function () { C.value = C.value.trimEnd() + " / "; }, 1700);
  }
  K.addEventListener("pointerdown", press); window.addEventListener("pointerup", release); window.addEventListener("pointercancel", release);
  K.addEventListener("keydown", press); K.addEventListener("keyup", release); K.addEventListener("contextmenu", function (e) { e.preventDefault(); });

  var h = new URLSearchParams(location.hash.slice(1)); if (M.alph[h.get("a")]) A.value = h.get("a");
  T.value = (h.get("t") || "").slice(0, 2000); if (T.value) fromText();
})();
