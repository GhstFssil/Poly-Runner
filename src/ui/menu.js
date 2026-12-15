
  // ---- Input ----
  var startBtn = document.getElementById('gostart');
  var resumeBtn = document.getElementById('bResume'), screenNow = 'main', controlsBack = 'main';
    function cpFill(dyn, reachedOnly) {                      // the Sandbox: the layout's checkpoints, in order, to start from (reachedOnly: just those she has reached this run)
    dyn.innerHTML = ''; if (level !== 3 || !SB) return;
    var list = SB.cps.filter(function (cg) { return !reachedOnly || cpTime[cg.n] !== undefined; });
    list.forEach(function (cg) {
      var b = document.createElement('button'); b.className = 'go2'; b.type = 'button'; b.textContent = 'Start From Checkpoint ' + cg.n;
      b.addEventListener('click', function () { spawnAt(L3_X + cg.x, cg.z, cg.n, -cg.th); begin(); });
      dyn.appendChild(b);
    });
    if (!list.length) { var nb = document.createElement('div'); nb.textContent = SB.cps.length ? 'No checkpoints reached yet.' : 'This layout has no checkpoints.'; nb.style.cssText = 'text-align:center;padding:6px;font-size:13px;opacity:.7'; dyn.appendChild(nb); }
  }

