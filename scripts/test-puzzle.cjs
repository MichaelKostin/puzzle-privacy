// Dependency-free interaction regression tests; browser rendering is checked separately.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
class Element {
  constructor() { this.children=[]; this.listeners={}; this.attributes={}; this.style={}; this.hidden=false; this.disabled=false; this.textContent=''; this.classes=new Set(); this.classList={add:x=>this.classes.add(x),remove:x=>this.classes.delete(x)}; }
  append(e) { this.children=this.children.filter(c=>c!==e); this.children.push(e); }
  setAttribute(k,v) { this.attributes[k]=v; }
  removeAttribute(k) { delete this.attributes[k]; }
  addEventListener(k,fn) { this.listeners[k]=fn; }
  fire(k,e={}) { this.listeners[k]?.(e); }
  focus() { this.focused=true; }
  setPointerCapture() {}
  cloneNode() { const e = new Element(); e.style={...this.style}; return e; }
  remove() { this.removed=true; }
  getBoundingClientRect() { return {left:100,top:100,right:200,bottom:200,width:100,height:100}; }
}
const strings=JSON.parse(fs.readFileSync('index.html','utf8').match(/id="game-strings" type="application\/json">(.*?)<\/script>/s)[1]);
const elements=Object.fromEntries(['.board','.tray','[role=status]','progress','.count','.completion','.replay','.game-ui','.fallback'].map(k=>[k,new Element()]));
const root={dataset:{image:'img/monkey.jpg'},querySelector:s=>elements[s]};
const doc=new Element(); doc.body=new Element();doc.createElement=()=>new Element();doc.querySelector=()=>root;doc.getElementById=()=>({textContent:JSON.stringify(strings)});
const win=new Element();
vm.runInNewContext(fs.readFileSync('js/puzzle.js','utf8'),{document:doc,window:win,Image:class {set src(v){this.onload();}},Math,Set,JSON});
const slots=elements['.board'].children;
const piece=n=>elements['.tray'].children.find(p=>p.attributes['aria-label']===`Piece ${n}`);
const count=()=>elements['.count'].textContent;
const replay=()=>elements['.replay'].fire('click');
assert.equal(elements['.fallback'].hidden,true);
assert.equal(slots.length,16);assert.equal(elements['.tray'].children.length,16);
piece(1).fire('click');slots[1].fire('click');assert.equal(count(),'0 / 16');assert.equal(elements['[role=status]'].textContent,strings.retry);
slots[0].fire('click');assert.equal(count(),'1 / 16');assert.equal(piece(1).hidden,true);assert.equal(slots[0].disabled,true);
// Duplicate event cannot increase progress.
piece(1).fire('click');slots[0].fire('click');assert.equal(count(),'1 / 16');
replay();
function start(n) {piece(n).fire('pointerdown',{button:0,pointerId:1,clientX:400,clientY:400});piece(n).fire('pointermove',{pointerId:1,clientX:150,clientY:150});}
function drop(n,x,y) {piece(n).fire('pointerup',{pointerId:1,clientX:x,clientY:y});}
start(1);drop(1,201,150);assert.equal(count(),'0 / 16'); // 49% overlap
start(1);drop(1,200,150);assert.equal(count(),'1 / 16'); // exactly 50%
replay(); start(2);piece(2).fire('pointercancel');drop(2,150,150);assert.equal(count(),'0 / 16');
start(2);win.fire('resize');drop(2,150,150);assert.equal(count(),'0 / 16');
start(2);doc.fire('keydown',{key:'Escape'});drop(2,150,150);assert.equal(count(),'0 / 16');
start(2);win.fire('blur');drop(2,150,150);assert.equal(count(),'0 / 16');
for(let n=1;n<=16;n++){ // pointerdown resets the deliberate post-drag click suppression
piece(n).fire('pointerdown',{button:0,pointerId:1,clientX:400,clientY:400});piece(n).fire('pointerup',{pointerId:1,clientX:400,clientY:400});piece(n).fire('click');slots[n-1].fire('click');}
assert.equal(count(),'16 / 16');assert.equal(elements['.completion'].hidden,false);assert.equal(elements['[role=status]'].textContent,strings.done);
replay();assert.equal(count(),'0 / 16');assert.equal(elements['.completion'].hidden,true);assert.equal(elements['.tray'].children.filter(p=>!p.hidden).length,16);
console.log('PASS: placement, overlap boundary, duplicate prevention, cancellation, resize, Escape, blur, completion and replay');
