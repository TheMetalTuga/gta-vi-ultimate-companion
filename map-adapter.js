/* Independent adapter for the documented Open GTA 6 Map guide protocol. */
(function(root){'use strict';
const base='https://gta6.fbritoferreira.com/';
const refs=Object.freeze({'meditation-002':Object.freeze({id:'meditation-002',screenshot:'screenshots/gta6-meditation-002.webp',x:438.4375,y:684.875})});
function url(){const u=new URL(base);u.searchParams.set('edition','standard');u.searchParams.set('lang','en');u.searchParams.set('kinds','');u.searchParams.set('labels','0');return u;}
function reference(id){if(!Object.hasOwn(refs,id))throw Error('Map reference is not in the reviewed test allowlist');return refs[id];}
function location(id){const r=reference(id),u=url();u.searchParams.set('id',r.id);return u.href;}
function screenshot(id){return new URL(reference(id).screenshot,base).href;}
// Raw DEFLATE stored blocks, independent of browser CompressionStream support.
function encode(g){const bytes=new TextEncoder().encode(JSON.stringify(g));if(bytes.length>100000)throw Error('Guide too large');const out=[];for(let i=0;i<bytes.length;){const n=Math.min(65535,bytes.length-i),last=i+n===bytes.length;out.push(last?1:0,n&255,n>>>8,(~n)&255,((~n)>>>8)&255);for(let j=0;j<n;j++)out.push(bytes[i+j]);i+=n;}let binary='';for(const b of out)binary+=String.fromCharCode(b);return btoa(binary).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');}
function guideFor(released,stage){if(!['all','1'].includes(stage))return null;const rows=released.filter(o=>o.stage==='1');if(!rows.length)return null;const steps=rows.map(o=>{const note=String(o.name);if(!note||note.length>200)throw Error('Invalid guide note');return {note};});const u=url();u.hash='guide='+encode({v:1,title:'Synthetic stage 1 — navigation test',author:'Ultimate Companion',lang:'en',intro:'Fictional tasks only. No gameplay progress is recorded by the map.',steps});return u.href;}
function pinTest(stage){if(!['all','1'].includes(stage))return null;const r=reference('meditation-002'),u=url();u.searchParams.set('view',`5/${r.x}/${r.y}`);u.hash='guide='+encode({v:1,title:'Previously revealed map reference test',author:'Ultimate Companion',lang:'en',intro:'Technical test only. No gameplay objective or credit.',steps:[{note:'Open the previously tested reference.'},{id:r.id,tip:'Check the map pin. Do not treat this as gameplay completion.'}]});return u.href;}
function releasedGuide(rows){const steps=rows.flatMap(o=>o.locationRefs.map(l=>({id:l.upstreamId,tip:String(o.safeName).slice(0,200)})));if(!steps.length)return null;const u=url();u.hash='guide='+encode({v:1,title:'Released stage route',author:'Ultimate Companion',lang:'en',intro:'Only references from released objectives. Map completion does not update gameplay progress.',steps});return u.href;}
const api={guideFor,pinTest,location,screenshot,releasedGuide};if(typeof module!=='undefined')module.exports=api;else root.MapAdapter=api;
})(typeof globalThis!=='undefined'?globalThis:this);
