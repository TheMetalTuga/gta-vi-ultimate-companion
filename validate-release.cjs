// Basic publish-time integrity checks; full behavior tests live in the separate development kit.
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const read=f=>fs.readFileSync(f,'utf8'),manifest=JSON.parse(read('version.json')),html=read('index.html');
assert.equal(manifest.schemaVersion,1);assert(html.includes('name="gta-vi-app-version" content="'+manifest.appVersion+'"'));assert(html.includes('Version '+manifest.appVersion+' · Explore'));
for(const f of ['manifest.webmanifest','sw.js','icon-192.png','icon-512.png','README.md','CHANGELOG.md','LICENSES.md','preview.png'])assert(fs.statSync(f).size>0,f);
const seen=new Set();for(const u of manifest.updates){assert(!seen.has(u.previousRevision));seen.add(u.previousRevision);assert.equal(u.file,'content-rev'+String(u.revision).padStart(3,'0')+'.json');const bytes=fs.readFileSync(u.file);assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),u.sha256);const p=JSON.parse(bytes);assert.equal(p.packageKind,'stage');assert.equal(p.catalogRevision,u.revision);assert.equal(p.previousRevision,u.previousRevision);assert.deepEqual([...p.releasedStageIds].sort(),[...u.releasedStageIds].sort());assert(!p.records.objectives.some(o=>o.objectiveId.startsWith('PKDEMO-')))}
const webmanifest=JSON.parse(read('manifest.webmanifest'));assert.equal(webmanifest.start_url,'./');assert.equal(webmanifest.scope,'./');for(const i of webmanifest.icons)assert(fs.statSync(i.src).size>0);
console.log('PASS release files, content digests, app version and manifest paths');
