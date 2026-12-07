// Schneller Logik-Check ohne Browser: fuehrt renderVals() fuer Mobil und Desktop aus
// und meldet Template-Loecher ({{ name }}), fuer die renderVals() keinen Wert liefert.
// Aufruf: node tools/check_logic.js "source/Leasing Plattform 3 - responsive - Kacheldesign.dc.html"
global.React = { createElement: (...a) => ({ a }), Fragment: 'f' };
global.window = { innerWidth: 375, addEventListener() {}, removeEventListener() {}, matchMedia: () => ({ matches: false, addEventListener() {} }) };
global.document = { documentElement: { clientWidth: 375 }, addEventListener() {}, removeEventListener() {}, querySelector: () => null, getElementById: () => null };
global.localStorage = { getItem: () => null, setItem() {} };
const fs = require('fs');
const s = fs.readFileSync(process.argv[2], 'utf8');
const js = s.slice(s.indexOf('class Component'), s.lastIndexOf('</script>'));
eval('class DCLogic{constructor(p){this.props=p||{}}setState(o){this.state=Object.assign({},this.state,typeof o==="function"?o(this.state):o)}forceUpdate(){}}\n' + js + '\n;global.C=Component');
const c = new C({}); if (!c.state) c.state = {};
const mk = s.slice(0, s.indexOf('<script type="text/x-dc"'));
const loopVars = new Set([...mk.matchAll(/\bas="(\w+)"/g)].map(m => m[1]).concat(['true', 'false']));
const names = new Set([...mk.matchAll(/\{\{\s*([A-Za-z_]\w*)/g)].map(m => m[1]).filter(n => !loopVars.has(n)));
let bad = 0;
for (const w of [375, 1280]) for (const logged of [false, true]) {
  c.state.winW = w; c.state.loggedIn = logged;
  const r = c.renderVals();
  const undef = [...names].filter(n => !(n in r));
  console.log(`winW=${w} loggedIn=${logged}: ok` + (undef.length ? `, fehlende Werte: ${undef.join(', ')}` : ''));
}
console.log('Logik-Check fertig');
