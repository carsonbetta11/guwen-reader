// Writes src/sc-chars.txt: every character the sidebar can show when 简 is on (OpenCC tw->cn of index.html + chapters/*.json). Run: node src/sc_chars.js <site-dir>  (needs lib/opencc-t2cn.js)
const fs=require('fs'),path=require('path');
const dir=process.argv[2];
global.window=global;
const code=fs.readFileSync(dir+'/lib/opencc-t2cn.js','utf8');
const m={exports:{}};new Function('exports','module','define',code+';return 0')(m.exports,m,undefined);
let O=m.exports.OpenCC||global.OpenCC; if(!O){O=(new Function(code+';return typeof OpenCC!=="undefined"?OpenCC:this.OpenCC'))();}
const conv=O.Converter({from:'tw',to:'cn'});
let t='';for(const f of ['index.html',...fs.readdirSync(dir+'/chapters').filter(x=>x.endsWith('.json')).map(x=>'chapters/'+x)])t+=fs.readFileSync(dir+'/'+f,'utf8');
const src=new Set(t);const out=new Set(conv(t));
const sc=[...out].filter(c=>c.codePointAt(0)>0x2e7f&&!src.has(c));
fs.writeFileSync(dir+'/src/sc-chars.txt',[...out].filter(c=>c.codePointAt(0)>0x2e7f).join(''));
console.log(sc.length,sc.join(''));
