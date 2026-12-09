import fs from 'fs';
import {feature, mesh} from 'topojson-client';
import {geoPath} from 'd3-geo';
const us = JSON.parse(fs.readFileSync('node_modules/us-atlas/states-albers-10m.json'));
const notLegal = new Set(['Alabama','Alaska','California','Georgia','Hawaii','Idaho','Minnesota','Oklahoma','South Carolina','Texas','Utah']);
const path = geoPath();
const states = feature(us, us.objects.states).features;
const LEGAL='#3B6064', RETAIL='#7FA3A7', ONLINE='#B9D2D4', NOT='#E3E5E7';
const retailOnly=new Set(['Mississippi','Montana','Nebraska','New Mexico','North Dakota','South Dakota','Washington','Wisconsin']);
const onlineOnly=new Set(['Tennessee','Vermont','Wyoming']);
const color=n=>notLegal.has(n)?NOT:retailOnly.has(n)?RETAIL:onlineOnly.has(n)?ONLINE:LEGAL;
let out = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 975 712" font-family="Helvetica, Arial, sans-serif">\n`;
out += `<text x="487.5" y="32" text-anchor="middle" font-size="26" font-weight="bold" fill="#333">Legal Sports Betting by State (2026)</text>\n<g transform="translate(0,50)">\n`;
const names=[];
for (const f of states) {
  const n=f.properties.name; names.push(n);
  out += `<path d="${path(f)}" fill="${color(n)}"><title>${n}</title></path>\n`;
}
out += `<path d="${path(mesh(us, us.objects.states, (a,b)=>a!==b))}" fill="none" stroke="#fff" stroke-width="1.2"/>\n</g>\n`;
const leg=[[LEGAL,'In person and online'],[RETAIL,'In person only'],[ONLINE,'Online only'],[NOT,'Not legal']];
const xs=[95,340,535,720];
leg.forEach(([c,t],i)=>{out+=`<rect x="${xs[i]}" y="680" width="22" height="22" fill="${c}" stroke="#999" stroke-width="0.5"/><text x="${xs[i]+30}" y="697" font-size="20" fill="#333">${t}</text>\n`;});
out += `</svg>\n`;
out = out.replace(/(\d+\.\d)\d+/g,'$1');
fs.writeFileSync('map.svg', out);
console.log(names.length, [...notLegal,...retailOnly,...onlineOnly].filter(x=>!names.includes(x)), names.filter(n=>color(n)===LEGAL).length, fs.statSync('map.svg').size);
