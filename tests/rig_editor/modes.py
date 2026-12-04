import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
import sys
from rig import *
g=Rig(draw=False); g.open()
print(g.ev("(function(){var R=document.getElementById('rigHost').shadowRoot;return Array.prototype.map.call(R.querySelectorAll('#modes [data-m], #modes2 [data-m]'),function(b){return b.getAttribute('data-m')+':'+b.textContent.trim()})})()"))
g.close()
