import fs from 'fs';
import {feature, mesh} from 'topojson-client';
import {geoPath} from 'd3-geo';
const us = JSON.parse(fs.readFileSync('node_modules/us-atlas/states-albers-10m.json'));
const notLegal = new Set(['Alabama','Alaska','California','Georgia','Hawaii','Idaho','Minnesota','Oklahoma','South Carolina','Texas','Utah']);
const path = geoPath();
const states = feature(us, us.objects.states).features;
const LEGAL='#3B6064', NOT='#d9dde0';
let out = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 975 690" font-family="Helvetica, Arial, sans-serif">\n`;
out += `<text x="487.5" y="32" text-anchor="middle" font-size="26" font-weight="bold" fill="#333">Legal Sports Betting by State (2026)</text>\n<g transform="translate(0,50)">\n`;
const names=[];
for (const f of states) {
  const n=f.properties.name; names.push(n);
  out += `<path d="${path(f)}" fill="${notLegal.has(n)?NOT:LEGAL}"><title>${n}</title></path>\n`;
}
out += `<path d="${path(mesh(us, us.objects.states, (a,b)=>a!==b))}" fill="none" stroke="#fff" stroke-width="1.2"/>\n</g>\n`;
out += `<rect x="250" y="650" width="22" height="22" fill="${LEGAL}"/><text x="280" y="667" font-size="20" fill="#333">Legal (in person, online, or both)</text>\n`;
out += `<rect x="610" y="650" width="22" height="22" fill="${NOT}"/><text x="640" y="667" font-size="20" fill="#333">Not legal</text>\n</svg>\n`;
out = out.replace(/(\d+\.\d)\d+/g,'$1');
fs.writeFileSync('map.svg', out);
console.log(names.length, [...notLegal].filter(x=>!names.includes(x)), fs.statSync('map.svg').size);
