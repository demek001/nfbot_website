/* Barra de cookies do Notinha (LGPD), igual em todas as páginas.
   - Fica fixa no rodapé até a pessoa escolher; não tem overlay e não trava a rolagem.
   - Escolha em localStorage 'cookieConsent': 'all' (Aceitar) ou 'essential' (Só essenciais).
   - Consent Mode v2 no modo avançado: cada página já declara o padrão 'denied' antes do gtag.js;
     aqui só se manda o 'update'. Clarity: consentv2 'granted' só com "Aceitar".
   - Enquanto a barra está aberta, --cookiebar-h guarda a altura dela (para o CTA fixo do celular). */
(function () {
  var KEY = 'cookieConsent';
  function ler() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function gravar(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  window.cookieConsentUpdate = function (v) {
    var s = v === 'all' ? 'granted' : 'denied';
    if (typeof gtag === 'function') {
      gtag('consent', 'update', { analytics_storage: s, ad_storage: s, ad_user_data: s, ad_personalization: s });
    }
  };
  window.cookieAceitar = function () {
    gravar('all');
    window.cookieConsentUpdate('all');
    if (window.clarity) clarity('consentv2', { ad_Storage: 'granted', analytics_Storage: 'granted' });
    if (typeof gtag === 'function') gtag('event', 'cookie_consent_update', { consent_choice: 'all' });
    fechar();
  };
  window.cookieEssenciais = function () {
    gravar('essential');
    window.cookieConsentUpdate('essential');
    fechar();
  };

  var barra = null;
  function medir() {
    if (!barra) return;
    var h = barra.offsetHeight;
    document.documentElement.style.setProperty('--cookiebar-h', h + 'px');
    document.body.style.paddingBottom = h + 'px';
  }
  function fechar() {
    if (barra && barra.parentNode) barra.parentNode.removeChild(barra);
    barra = null;
    document.documentElement.style.removeProperty('--cookiebar-h');
    document.body.style.paddingBottom = '';
    window.removeEventListener('resize', medir);
  }

  function montar() {
    if (ler()) return;
    var css = document.createElement('style');
    css.textContent =
      '#cookieBar{position:fixed;left:0;right:0;bottom:0;z-index:9999;background:#161b22;border-top:1px solid #30363d;' +
      'color:#c9d1d9;font:400 13px/1.35 "DM Sans",system-ui,sans-serif;padding:8px 12px;padding-bottom:calc(8px + env(safe-area-inset-bottom,0px))}' +
      '#cookieBar .cb-in{max-width:980px;margin:0 auto;display:flex;align-items:center;gap:10px}' +
      '#cookieBar p{flex:1;min-width:0;margin:0}' +
      '#cookieBar a{color:#3fb0ae;text-decoration:underline}' +
      '#cookieBar .cb-bt{display:flex;gap:6px;flex-shrink:0}' +
      '#cookieBar button{font:inherit;font-size:13px;border-radius:100px;padding:7px 12px;cursor:pointer;white-space:nowrap;min-height:34px}' +
      '#cookieBar .cb-ess{background:transparent;color:#c9d1d9;border:1px solid #484f58}' +
      '#cookieBar .cb-ok{background:#288A89;color:#fff;border:1px solid #288A89;font-weight:600}' +
      '#cookieBar button:focus-visible,#cookieBar a:focus-visible{outline:2px solid #3fb0ae;outline-offset:2px}' +
      '@media(max-width:400px){#cookieBar{font-size:12px;padding-left:10px;padding-right:10px}#cookieBar button{padding:7px 10px;font-size:12.5px}}';
    document.head.appendChild(css);

    barra = document.createElement('div');
    barra.id = 'cookieBar';
    barra.setAttribute('role', 'region');
    barra.setAttribute('aria-label', 'Aviso de cookies');
    barra.innerHTML =
      '<div class="cb-in">' +
      '<p>Cookies de análise e anúncios só com o seu OK. <a href="/cookies.html">Saiba mais</a></p>' +
      '<div class="cb-bt">' +
      '<button type="button" class="cb-ess">Só essenciais</button>' +
      '<button type="button" class="cb-ok">Aceitar</button>' +
      '</div></div>';
    barra.querySelector('.cb-ess').addEventListener('click', window.cookieEssenciais);
    barra.querySelector('.cb-ok').addEventListener('click', window.cookieAceitar);
    document.body.appendChild(barra);
    medir();
    window.addEventListener('resize', medir);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', montar);
  else montar();
})();
