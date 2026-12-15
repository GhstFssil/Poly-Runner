  // ---- Tavern Account: sign in/out with the one account shared by the Tavern's apps (Bloodsoup Hell, Lifebrained, the landing). Sign-in stays local to this game; nothing is stored in the account yet ----
  // The Tavern project: its URL and PUBLISHABLE key only (never the secret key). While either is '', the Tavern Account button stays hidden and the library never runs.
  var TAVERN_URL = 'https://gncvcjotrtwegrxtsttu.supabase.co', TAVERN_KEY = 'sb_publishable_JxtoBDCEOfYSvXPBTphyvw_sYFiLMUY';
  var tavern = { sb: null, user: null, busy: false, back: 'main' };
  function tavernStart() {
    var bM = document.getElementById('bAcct'), bP = document.getElementById('bPAcct');
    var ok = false; try { ok = !!TAVERN_KEY && new URL(TAVERN_URL).protocol === 'https:'; } catch (e) { ok = false; }
    if (!ok) return;                                          // locked: the menus look exactly as before
    var lib = document.getElementById('supabase-lib');
    if (!window.supabase && lib) { var s = document.createElement('script'); s.textContent = lib.textContent; document.head.appendChild(s); }   // the vendored supabase-js runs only now
    if (!window.supabase || !window.supabase.createClient) return;
    tavern.sb = window.supabase.createClient(TAVERN_URL, TAVERN_KEY);
    bM.hidden = false; bP.hidden = false;
    var who = document.getElementById('acWho'), pw = document.getElementById('acPw'), msg = document.getElementById('acMsg');
    var line = document.getElementById('acLine'), form = document.getElementById('acForm'), outB = document.getElementById('acOut');
    function show() {
      var u = tavern.user;
      line.textContent = u ? 'Signed in as ' + u.username + (u.name ? ' (' + u.name + ')' : '') + (u.dev ? ', Dev' : '') : 'Not signed in.';
      form.hidden = !!u; outB.hidden = !u; msg.textContent = '';
      bM.textContent = bP.textContent = u ? 'Tavern Account: ' + u.username : 'Tavern Account';
    }
    async function loadUser(user) {
      var me = { id: user.id, username: '', name: '', dev: false };
      try { var p = await tavern.sb.from('profiles').select('username,name').eq('id', user.id).maybeSingle(); if (p.data) { me.username = p.data.username || ''; me.name = p.data.name || ''; } } catch (e) {}
      if (!me.username) me.username = (user.user_metadata || {}).username || String(user.email || '').split('@')[0];
      try { var d = await tavern.sb.rpc('is_dev'); me.dev = !d.error && d.data === true; } catch (e) { me.dev = false; }
      return me;
    }
    function open(back) { tavern.back = back; show(); showScreen('acct'); if (!tavern.user) who.focus(); }
    bM.addEventListener('click', function (e) { e.stopPropagation(); open('main'); });
    bP.addEventListener('click', function (e) { e.stopPropagation(); open('pause'); });
    document.getElementById('acBack').addEventListener('click', function (e) { e.stopPropagation(); showScreen(tavern.back); });
    [who, pw].forEach(function (el) {                         // typing here must not reach the game's keys (W A S D, Q / E, Space)
      ['keydown', 'keyup'].forEach(function (t) { el.addEventListener(t, function (e) { e.stopPropagation(); if (t === 'keydown' && e.code === 'Escape') showScreen(tavern.back); }); });
    });
    form.addEventListener('submit', async function (e) {
      e.preventDefault(); e.stopPropagation();
      if (tavern.busy) return;
      var w = who.value.trim(), p = pw.value;
      if (!w || !p) { msg.textContent = 'Enter your username (or email) and password.'; return; }
      tavern.busy = true; msg.textContent = 'Signing in...';
      try {
        var email = w.toLowerCase();
        if (w.indexOf('@') < 0) {
          var f = await tavern.sb.rpc('login_email', { p_username: w });
          if (f.error) throw new Error('Could not sign in. Try again in a moment.');
          if (!f.data) throw new Error('Username or password is incorrect.');
          email = f.data;
        }
        var r = await tavern.sb.auth.signInWithPassword({ email: email, password: p });
        if (r.error) throw new Error(/invalid/i.test(r.error.message || '') ? 'Username or password is incorrect.' : 'Could not sign in. Try again in a moment.');
        tavern.user = await loadUser(r.data.user); pw.value = ''; show();
      } catch (err) { msg.textContent = err.message || 'Could not sign in.'; }
      tavern.busy = false;
    });
    outB.addEventListener('click', async function (e) {
      e.stopPropagation();
      try { await tavern.sb.auth.signOut(); } catch (err) {}
      tavern.user = null; show();
    });
    tavern.sb.auth.getSession().then(async function (r) {
      if (r.data && r.data.session) tavern.user = await loadUser(r.data.session.user);
      show();
    }, function () { show(); });
  }
  // just after the first frame, so the sign-in library does not hold that frame back; the button appears then
  requestAnimationFrame(function () { if (window.requestIdleCallback) requestIdleCallback(tavernStart, { timeout: 500 }); else setTimeout(tavernStart, 0); });
