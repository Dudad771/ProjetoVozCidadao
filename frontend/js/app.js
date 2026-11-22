/* VozCidadão — lógica do front-end (JavaScript puro). */
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const SAMPLE = 'Quero encontrar um posto de saúde perto de mim.';

/* ---------- Dados simulados (INTEGRAÇÃO FUTURA: API de unidades de saúde) ---------- */
const UNITS = [
  { id: 1, type: 'UBS', full: 'Unidade Básica de Saúde', name: 'UBS Boa Vista', addr: 'Rua das Flores, 142 — Boa Vista', dist: '650 m', min: 8, open: true, hours: 'Segunda a sexta, das 7h às 17h', tel: '(81) 3355-0101',
    services: ['Clínica geral', 'Pediatria', 'Ginecologia', 'Vacinação', 'Curativos', 'Pré-natal'],
    steps: ['Siga em frente pela Rua das Flores.', 'Vire à esquerda na próxima esquina.', 'Continue por 300 metros.', 'A unidade estará à sua direita.'] },
  { id: 2, type: 'UPA', full: 'Unidade de Pronto Atendimento', name: 'UPA Santo Amaro', addr: 'Av. Caxangá, 890 — Santo Amaro', dist: '1,2 km', min: 15, open: true, hours: '24 horas, todos os dias', tel: '(81) 3355-0202',
    services: ['Urgência', 'Emergência', 'Clínica médica', 'Raio-X'],
    steps: ['Siga pela Av. Caxangá no sentido centro.', 'Atravesse a segunda faixa de pedestres.', 'Continue por 900 metros.', 'A unidade estará à sua esquerda.'] },
  { id: 3, type: 'Policlínica', full: 'Policlínica', name: 'Policlínica Centro de Saúde', addr: 'Rua da Aurora, 300 — Boa Vista', dist: '2,1 km', min: 26, open: false, hours: 'Segunda a sexta, das 8h às 16h', tel: '(81) 3355-0303',
    services: ['Especialidades', 'Exames', 'Cardiologia', 'Ortopedia'],
    steps: ['Siga pela Rua da Aurora.', 'Passe pela ponte.', 'Continue por 1,5 km.', 'A unidade estará à sua direita.'] }
];
const ICON = n => `<svg><use href="#i-${n}"/></svg>`;
const metersText = d => d.replace(' m', ' metros');

/* ---------- Estado e navegação ---------- */
const state = { n: 1, stack: [], text: SAMPLE, unit: UNITS[0] };
const TITLES = {
  2: ['VOZCIDADÃO', 'Atendimento por voz'], 3: ['VOZCIDADÃO', 'Atendimento por voz'],
  4: ['ATENDIMENTO POR VOZ', 'Comando recebido'], 5: ['ETAPA 1 DE 2', 'Confirmar busca'], 6: ['ETAPA 2 DE 2', 'Permitir localização'],
  7: [() => `${UNITS.length} RESULTADOS ENCONTRADOS`, 'Unidades próximas'], 8: ['REDE MUNICIPAL DE SAÚDE', 'Detalhes da unidade'],
  9: [() => state.unit.name.toUpperCase(), 'Como chegar?'], 10: [() => `TRAJETO A PÉ · ${state.unit.min} MIN`, 'Orientação']
};

function go(n, { replace = false, back = false } = {}) {
  if (state.n === 3 || state.n === 9) cancelListening();
  if (!back && !replace && state.n !== n) state.stack.push(state.n);
  state.n = n;
  $$('.screen').forEach(s => s.classList.toggle('on', +s.dataset.screen === n));
  const t = TITLES[n];
  $('#sub').hidden = !t;
  if (t) { const f = v => (typeof v === 'function' ? v() : v); $('#subKick').textContent = f(t[0]); $('#subTitle').textContent = f(t[1]); }
  $$('.said').forEach(e => (e.textContent = `“${state.text}”`));
  if (n === 3) startListening(text => { state.text = text; go(4, { replace: true }); });
  if (n === 7) renderResults();
  if (n === 8) renderDetails();
  if (n === 9) renderChat();
  if (n === 10) renderRoute();
  $('.screen.on .body')?.scrollTo(0, 0);
}
const goBack = () => go(state.stack.length ? state.stack.pop() : 1, { back: true });

/* ---------- Reconhecimento de voz (Web Speech API, com simulação como alternativa) ---------- */
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
let rec = null, onDone = null, finalText = '';
function startListening(cb) {
  onDone = cb; finalText = '';
  if (!SR) { toast('Seu navegador não suporta voz: usando frase de exemplo (simulação).'); return; }
  try {
    rec = new SR(); rec.lang = 'pt-BR'; rec.interimResults = false;
    rec.onresult = e => (finalText = [...e.results].map(r => r[0].transcript).join(' '));
    rec.onerror = e => { if (e.error === 'not-allowed') toast('Microfone bloqueado: usando frase de exemplo (simulação).'); };
    rec.onend = () => finish(finalText);
    rec.start();
  } catch { rec = null; }
}
function stopListening() { if (rec) rec.stop(); else finish(''); }
function finish(text) {
  const cb = onDone; onDone = null; rec = null;
  if (cb) cb((text || '').trim() ? text.trim().replace(/^./, c => c.toUpperCase()) + (/[.?!]$/.test(text.trim()) ? '' : '.') : SAMPLE);
}
function cancelListening() { onDone = null; if (rec) { rec.onend = null; try { rec.abort(); } catch {} rec = null; } }

/* ---------- Voz sintetizada ---------- */
function speak(text) {
  if (!('speechSynthesis' in window)) return toast('Seu navegador não suporta leitura em voz alta.');
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text); u.lang = 'pt-BR'; speechSynthesis.speak(u);
}

/* ---------- Renderização das telas dinâmicas ---------- */
function renderResults() {
  $('#results').innerHTML = UNITS.map((u, i) => `
    <article class="ucard">
      <span class="num">${i + 1}</span>
      <div class="tags"><span class="badge b-blue">${u.type}</span>${u.open ? '<span class="badge b-green">Aberto agora</span>' : ''}</div>
      <h3>${u.name}</h3><div class="addr">${u.addr}</div>
      <div class="meta"><span>${ICON('pin')}<b>${u.dist}</b></span><span>${ICON('clock')}<b>${u.min} min a pé</b></span></div>
      <button class="btn ghost" data-unit="${u.id}">Ver detalhes ${ICON('next')}</button>
    </article>`).join('');
}
function renderDetails() {
  const u = state.unit;
  $('#details').innerHTML = `
    <div class="hdrblue"><span class="ic">${ICON('heart')}</span><div><small>${u.full.toUpperCase()}</small><h3>${u.name}</h3>${u.open ? '<span class="st"><i></i>Aberta agora</span>' : '<span class="st">Fechada no momento</span>'}</div></div>
    <div class="info">
      <div class="row">${ICON('pin')}<h4>ENDEREÇO</h4><p>${u.addr}</p><span class="mut">Recife, PE · ${u.dist} de distância</span></div>
      <div class="row">${ICON('clock')}<h4>HORÁRIO DE ATENDIMENTO</h4><p>${u.hours}</p></div>
      <div class="row">${ICON('phone')}<h4>TELEFONE</h4><p><a href="tel:${u.tel.replace(/\D/g, '')}" style="color:inherit">${u.tel}</a></p></div>
      <div class="row">${ICON('heart')}<h4>SERVIÇOS DISPONÍVEIS</h4><div class="chips">${u.services.map(s => `<span>${s}</span>`).join('')}</div></div>
    </div>`;
}
function answerFor(u) { return `A ${u.name} fica a ${metersText(u.dist)}. O trajeto a pé leva cerca de ${u.min} minutos.`; }
function renderChat() {
  $('#userMsg').textContent = '“Como faço para chegar?”';
  $('#botMsg').textContent = answerFor(state.unit);
  $('#micAsk').classList.remove('listening');
  $('#askHint').textContent = 'Toque no microfone e diga como quer chegar.';
}
function renderRoute() {
  const u = state.unit;
  $('#route').innerHTML = `
    <div class="hdrblue"><span class="ic">${ICON('pin')}</span><div><small>DESTINO</small><h3>${u.name}</h3><span class="st">${metersText(u.dist)} de distância</span></div></div>
    <ol class="steps">${u.steps.map((s, i) => `<li><span class="num">${i + 1}</span>${s}</li>`).join('')}</ol>`;
}

/* ---------- Eventos ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('[data-go],[data-act],[data-unit],[data-modal]');
  if (!t) return;
  if (t.dataset.go) go(+t.dataset.go, { replace: 'replace' in t.dataset });
  else if (t.dataset.act === 'back') goBack();
  else if (t.dataset.unit) { state.unit = UNITS.find(u => u.id === +t.dataset.unit); go(8); }
  else if (t.dataset.modal) { e.preventDefault(); openModal(t.dataset.modal); }
});
$('#btnBack').onclick = goBack;
$('#micStop').onclick = stopListening;
$('#micAsk').onclick = () => {
  $('#micAsk').classList.add('listening'); $('#askHint').textContent = 'Estou ouvindo. Pode falar…';
  startListening(text => {
    $('#micAsk').classList.remove('listening'); $('#askHint').textContent = 'Toque no microfone para perguntar de novo.';
    $('#userMsg').textContent = `“${text === SAMPLE ? 'Como faço para chegar?' : text}”`;
    $('#botMsg').textContent = answerFor(state.unit); speak(answerFor(state.unit));
  });
};
$('#btnAllow').onclick = () => {
  if (!navigator.geolocation) { toast('Localização indisponível: usando região central (simulação).'); return go(7); }
  navigator.geolocation.getCurrentPosition(
    () => go(7), // INTEGRAÇÃO FUTURA: enviar coordenadas à API para calcular distâncias reais
    () => { toast('Não foi possível obter a localização: usando região central (simulação).'); go(7); },
    { timeout: 8000 });
};
$('#btnDeny').onclick = () => { toast('Tudo bem. Mostrando unidades da região central.'); go(7); };
$('#btnMap').onclick = () => window.open('https://www.google.com/maps/dir/?api=1&travelmode=walking&destination=' + encodeURIComponent(state.unit.name + ', ' + state.unit.addr.split('—')[1].trim() + ', Recife, PE'), '_blank', 'noopener');
$('#btnListen').onclick = () => speak(`Trajeto até a ${state.unit.name}. ` + state.unit.steps.map((s, i) => `Passo ${i + 1}. ${s}`).join(' '));

/* ---------- Acessibilidade: contraste e tamanho da fonte (salvo no LocalStorage) ---------- */
const prefs = (() => { try { return JSON.parse(localStorage.getItem('vc-prefs')) || {}; } catch { return {}; } })();
function applyPrefs() {
  document.body.classList.toggle('hc', !!prefs.hc);
  $('#btnContrast').setAttribute('aria-pressed', !!prefs.hc);
  document.documentElement.style.fontSize = (prefs.fs || 16) + 'px';
  try { localStorage.setItem('vc-prefs', JSON.stringify(prefs)); } catch {}
}
$('#btnContrast').onclick = () => { prefs.hc = !prefs.hc; applyPrefs(); };
$('#btnFontUp').onclick = () => { prefs.fs = Math.min(22, (prefs.fs || 16) + 2); applyPrefs(); };
$('#btnFontDown').onclick = () => { prefs.fs = Math.max(13, (prefs.fs || 16) - 2); applyPrefs(); };

/* ---------- Toast e modais ---------- */
let tt;
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => t.classList.remove('show'), 3500); }
const MODAIS = {
  ouvidoria: ['Ouvidoria', 'Para elogios, sugestões, reclamações ou denúncias, ligue 156 (Central de Atendimento da Prefeitura do Recife). Neste protótipo, o canal é apenas ilustrativo.'],
  lgpd: ['Política de privacidade (LGPD)', 'Sua voz não é armazenada e sua localização é usada somente durante a busca, em conformidade com a Lei Geral de Proteção de Dados (Lei 13.709/2018). Texto ilustrativo do protótipo.'],
  acess: ['Acessibilidade', 'Use os botões no topo para alternar o alto contraste e aumentar (A+) ou diminuir (A−) o tamanho da fonte. Suas escolhas ficam salvas neste navegador.']
};
function openModal(k) { $('#dlgTitle').textContent = MODAIS[k][0]; $('#dlgText').textContent = MODAIS[k][1]; $('#dlg').showModal(); }
$('#dlgClose').onclick = () => $('#dlg').close();

applyPrefs();
go(1, { replace: true });
