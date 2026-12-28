// Run from repository root:
// node scripts/check_heawood_triple_cover_independent.js output/heawood-triple-covers-part1.json output/heawood-triple-covers-part2.json
const fs=require("fs");
const ROWS=process.argv.slice(2).flatMap(p=>JSON.parse(fs.readFileSync(p,"utf8")).rows);
"use strict";
const range=n=>Array.from({length:n},(_,i)=>i);
const perms=a=>a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]));
const parity=x=>{let s=0;while(x){s^=1;x&=x-1;}return s;};
const V=range(7).map(i=>i+1), flags=V.flatMap(p=>V.flatMap(l=>parity(p&l)===0?[[p-1,l-1]]:[]));
const tree=[0,1,2,3,4,5,6,7,8,9,12,15,18], cot=[10,11,13,14,16,17,19,20];
const ps=perms(range(3)), idx=p=>ps.findIndex(q=>p.every((x,i)=>q[i]===x));
const mul=ps.map(a=>ps.map(b=>idx(b.map(x=>a[x])))),inv=mul.map(a=>a.indexOf(0));
const lineMasks=range(7).map(l=>flags.filter(f=>f[1]===l).reduce((s,f)=>s|(1<<f[0]),0));
const maps=[];
for(const p of perms(range(7))){
 const target=lineMasks.map(m=>lineMasks.indexOf(range(7).reduce((s,j)=>s|((m>>j&1)<<p[j]),0)));
 if(target.some(x=>x<0))continue;
 for(let flip=0;flip<2;flip++)maps.push({flip,edge:flags.map(([a,b])=>flags.findIndex(([x,y])=>flip?x===target[b]&&y===p[a]:x===p[a]&&y===target[b]))});
}
if(maps.length!==336)throw Error("aut");
const adj=range(14).map(()=>[]);
for(const e of tree){const [a,b]=flags[e];adj[a].push([b+7,e,1]);adj[b+7].push([a,e,0]);}
const bfs=[0], order=[],seenB=new Set(bfs);
for(let i=0;i<bfs.length;i++)for(const [v,e,dir] of adj[bfs[i]])if(!seenB.has(v)){seenB.add(v);bfs.push(v);order.push([bfs[i],v,e,dir]);}
if(bfs.length!==14)throw Error("tree");
function decode(r){let s=range(21).map(()=>0);for(const e of cot){s[e]=r%6;r=Math.floor(r/6);}return s;}
function orbit(s){
 const out=new Set();
 for(const m of maps){let z=range(21).map(()=>0),h=range(14).map(()=>0);
  for(let e=0;e<21;e++)z[m.edge[e]]=m.flip?inv[s[e]]:s[e];
  for(const [u,v,e,dir] of order)h[v]=mul[h[u]][dir?inv[z[e]]:z[e]];
  let a=cot.map(e=>{const [p,l]=flags[e];return mul[mul[h[l+7]][z[e]]][inv[h[p]]];});
  for(let g=0;g<6;g++){let r=0;for(let i=7;i>=0;i--)r=6*r+mul[mul[g][a[i]]][inv[g]];out.add(r);}
 }
 return out;
}
function conn(s){let reach=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(const e of cot){let v=ps[s[e]][q[i]];if(!reach.has(v)){reach.add(v);q.push(v);}}return q.length===3;}
const seen=new Uint8Array(6**8), hist={},oh={},cyh={};let masks=0,wits=0,orbitSum=0;
for(const [r,sz,cyc,beta,mask,B,scans] of ROWS){
 let s=decode(r),o=orbit(s);if(o.size!==sz||Math.min(...o)!==r||!conn(s))throw Error("orbit");
 for(const z of o){if(seen[z])throw Error("overlap");seen[z]=1;orbitSum++;}
 const cy=s.every(v=>v===0||v===3||v===4);if(cy!==cyc)throw Error("regular");
 let N=range(21).map(()=>[]);
 for(let e=0;e<21;e++){let [a,b]=flags[e];for(let t=0;t<3;t++)N[3*b+ps[s[e]][t]].push(3*a+t);}
 if(N.some(a=>a.length!==3)||range(21).some(p=>N.filter(n=>n.includes(p)).length!==3))throw Error("graph");
 const pop=x=>{let n=0;while(x){n++;x&=x-1;}return n;};
 let P=range(21).filter(i=>mask>>i&1), Z=N.filter(n=>n.every(v=>!(mask>>v&1))).length, singles=new Set();
 for(const n of N){let hit=n.filter(v=>mask>>v&1);if(hit.length===1)singles.add(hit[0]);}
 if(P.length+B.length!==beta||P.length+Z+singles.size!==beta||new Set(B).size!==B.length||B.some(i=>N[i].filter(v=>P.includes(v)).length>1)||P.some(p=>B.filter(j=>N[j].includes(p)).length>1))throw Error("witness");
 if(scans%(1<<18)!==0||scans<1||scans>1<<21||(beta<24&&scans!==1<<21)||(beta===24&&(mask<scans-(1<<18)||mask>=scans)))throw Error("scan");
 hist[beta]=(hist[beta]||0)+sz;oh[beta]=(oh[beta]||0)+1;if(cyc)cyh[beta]=(cyh[beta]||0)+1;masks+=scans;wits++;
}
let dc=0;
for(let r=0;r<seen.length;r++)if(!seen[r]){if(conn(decode(r)))throw Error("uncovered connected");dc++;}
console.log(JSON.stringify({wits,orbitSum,dc,hist,oh,cyh,masks,automorphisms:maps.length}));
