// Brand assets for the probashi cartoon channel (owner 2026-12-16): logo, YouTube banner, Facebook cover, thumbnails.
// Loaded into tools/cartoon/cartoon.html (reuses character()/background() drawing). Each fn returns full-page HTML.
const BRAND={name:'বাংলা মাটির গল্প',en:'Bangla Matir Golpo',tag:'বাংলা কার্টুন গল্প • জীবনের গল্প',series:'দূর পরবাসে'};
const ST=(o)=>Object.assign({t:1.3,seed:0,blink:0,mouth:0,talking:false,face:'neutral',look:.5,tear:0},o||{});
const FONT=`<style>@font-face{font-family:HS;src:url(../../assets/HindSiliguri-Bold.ttf);font-weight:700}@font-face{font-family:MS;src:url(../../assets/fonts/Montserrat-VF.ttf);font-weight:100 900}*{margin:0;padding:0}body{overflow:hidden;background:#000}</style>`;
function emblem(r){ // round emblem: village house at the bottom, plane flying away on a dotted heart path, moon
 return `<g><defs><linearGradient id="eg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E2A4F"/><stop offset=".62" stop-color="#1F5F7A"/><stop offset="1" stop-color="#F2A65A"/></linearGradient><clipPath id="ec"><circle r="${r}"/></clipPath></defs>
 <circle r="${r}" fill="url(#eg)"/><g clip-path="url(#ec)">
 ${Array.from({length:26}).map((_,i)=>`<circle cx="${Math.cos(i*2.4)*r*.8}" cy="${-r*.2-Math.abs(Math.sin(i*1.7))*r*.7}" r="${r*.008+(i%3)*r*.004}" fill="#fff" opacity=".8"/>`).join('')}
 <circle cx="${r*.42}" cy="${-r*.52}" r="${r*.13}" fill="#FFF3C4"/><circle cx="${r*.48}" cy="${-r*.56}" r="${r*.11}" fill="#14365e"/>
 <path d="M${-r*.62} ${r*.35} C${-r*.75} ${-r*.05} ${-r*.25} ${-r*.35} 0 ${-r*.08} C${r*.25} ${-r*.35} ${r*.62} ${-r*.2} ${r*.36} ${-r*.42}" stroke="#FFD54A" stroke-width="${r*.028}" fill="none" stroke-dasharray="${r*.05} ${r*.045}" stroke-linecap="round"/>
 <g transform="translate(${r*.4} ${-r*.44}) rotate(-38) scale(${r/420})"><path d="M-70 -9 L60 -9 C80 -9 95 -4 100 0 C95 4 80 9 60 9 L-70 9Z" fill="#fff" stroke="#3A2418" stroke-width="5"/><path d="M-5 -8 L-40 -62 L-18 -62 L30 -8Z M-5 8 L-40 62 L-18 62 L30 8Z" fill="#fff" stroke="#3A2418" stroke-width="5"/><path d="M-62 -8 L-80 -36 L-66 -36 L-44 -8Z" fill="#E11D48" stroke="#3A2418" stroke-width="4"/></g>
 <path d="M${-r} ${r*.55} C${-r*.4} ${r*.42} ${r*.4} ${r*.5} ${r} ${r*.4} L${r} ${r} L${-r} ${r}Z" fill="#2F6F2C"/>
 ${palm(-r*.55,r*.5,r/1150,1)}${banana(r*.62,r*.52,r/900,1)}${tinHouse(0,r*.55,r/900,true)}
 </g><circle r="${r}" fill="none" stroke="#FFD54A" stroke-width="${r*.05}"/></g>`}
function logo(){const S=1024;return FONT+`<svg width="${S}" height="${S}" viewBox="0 0 ${S} ${S}"><rect width="${S}" height="${S}" fill="#0E2A4F"/>
 <g transform="translate(512 430)">${emblem(360)}</g>
 <rect x="62" y="768" width="900" height="176" rx="88" fill="#FFD54A" stroke="#3A2418" stroke-width="10"/>
 <text x="512" y="892" text-anchor="middle" font-family="HS" font-weight="700" font-size="100" fill="#3A2418">${BRAND.name}</text></svg>`}
function scenePanorama(W,H){ // left: Bangladesh village with mother & sister; right: desert work camp with Rafik on the phone; plane between
 const g=(x,y,s,id,st,flip)=>`<g transform="translate(${x} ${y}) scale(${(flip?-1:1)*s} ${s})">${character(id,ST(st))}</g>`;
 return `<defs><linearGradient id="bs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7EC8F0"/><stop offset=".5" stop-color="#F3B57A"/><stop offset="1" stop-color="#F08A3C"/></linearGradient></defs>
 <filter id="blur"><feGaussianBlur stdDeviation="${H*.03}"/></filter><rect width="${W}" height="${H}" fill="url(#bs)"/>
 ${cloud(W*.12,H*.2,H/900)}${cloud(W*.3,H*.12,H/1100)}<circle cx="${W*.86}" cy="${H*.2}" r="${H*.09}" fill="#FFF1A8"/>
 <path d="M0 ${H*.66} C${W*.2} ${H*.6} ${W*.35} ${H*.66} ${W*.5} ${H*.64} L${W*.5} ${H} L0 ${H}Z" fill="#6FB257"/>
 <path d="M${W*.5} ${H*.64} C${W*.65} ${H*.58} ${W*.8} ${H*.66} ${W} ${H*.6} L${W} ${H} L${W*.5} ${H}Z" fill="#E3B36A"/>
 ${tree(W*.03,H*.66,H/2400)}${palm(W*.06,H*.67,H/1500,1)}${tinHouse(W*.13,H*.7,H/1700,false)}${banana(W*.3,H*.7,H/1900,1)}
 <g transform="translate(${W*.62} ${H*.64}) scale(${H/1500})"><g stroke="#3A2418" stroke-width="5" fill="#9CA3AF"><rect x="0" y="-560" width="30" height="560"/><rect x="0" y="-580" width="560" height="26"/></g><g fill="none" stroke="#7C6A55" stroke-width="14">${[0,1,2,3].map(r=>`<rect x="280" y="${-470+r*118}" width="520" height="118"/>`).join('')}</g></g>
 ${palm(W*.95,H*.64,H/1700,1)}
 <path d="M${W*.3} ${H*.5} C${W*.38} ${H*.25} ${W*.5} ${H*.12} ${W*.62} ${H*.17}" stroke="#fff" stroke-width="${H*.008}" fill="none" stroke-dasharray="${H*.025} ${H*.02}" opacity=".9"/>
 <g transform="translate(${W*.62} ${H*.17}) rotate(10) scale(${H/700})"><path d="M-70 -9 L60 -9 C80 -9 95 -4 100 0 C95 4 80 9 60 9 L-70 9Z" fill="#fff" stroke="#3A2418" stroke-width="5"/><path d="M-5 -8 L-40 -62 L-18 -62 L30 -8Z M-5 8 L-40 62 L-18 62 L30 8Z" fill="#fff" stroke="#3A2418" stroke-width="5"/><path d="M-62 -8 L-80 -36 L-66 -36 L-44 -8Z" fill="#E11D48" stroke="#3A2418" stroke-width="4"/></g>
 ${g(W*.22,H*1.02,H/1250,'mother',{face:'sad',look:.7})}${g(W*.3,H*1.02,H/1500,'mim',{face:'sad',look:.7})}
 ${g(W*.8,H*1.02,H/1150,'rafik',{face:'sad',prop:'phone',outfit:'work',look:-.6},true)}`}
function titleBlock(x,y,size,sub){return `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="${size*.1}" rx="${size*3.4}" ry="${size*1.1}" fill="rgba(20,12,5,.35)" filter="url(#blur)"/><text text-anchor="middle" font-family="HS" font-weight="700" font-size="${size}" fill="#fff" stroke="#3A2418" stroke-width="${size*.11}" paint-order="stroke" style="paint-order:stroke">${BRAND.name}</text>
 <rect x="${-(sub.length*size*.115+size*.35)/1}" y="${size*.28}" width="${(sub.length*size*.115+size*.35)*2}" height="${size*.62}" rx="${size*.31}" fill="#FFD54A" stroke="#3A2418" stroke-width="${size*.04}"/><text y="${size*.73}" text-anchor="middle" font-family="HS" font-weight="700" font-size="${size*.38}" fill="#3A2418">${sub}</text></g>`}
function ytBanner(){const W=2560,H=1440;return FONT+`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${scenePanorama(W,H)}<rect x="${(W-1546)/2}" y="${(H-423)/2}" width="1546" height="423" fill="rgba(0,0,0,.0)"/>${titleBlock(W/2,H/2+40,190,BRAND.tag)+`<text x="${W/2}" y="${H/2+290}" text-anchor="middle" font-family="HS" font-weight="700" font-size="64" fill="#fff" stroke="#3A2418" stroke-width="10" style="paint-order:stroke">নতুন সিরিজ: দূর পরবাসে ✈ প্রবাসীদের গল্প</text>`}</svg>`}
function fbCover(){const W=1640,H=624;return FONT+`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${scenePanorama(W,H)}${titleBlock(W/2,H*.42,120,BRAND.tag)+`<text x="${W/2}" y="${H*.42+175}" text-anchor="middle" font-family="HS" font-weight="700" font-size="44" fill="#fff" stroke="#3A2418" stroke-width="8" style="paint-order:stroke">নতুন সিরিজ: দূর পরবাসে ✈</text>`}</svg>`}
function thumb(o){ // YouTube thumbnail 1280x720
 const W=1280,H=720;const g=(x,y,s,id,st,flip)=>`<g transform="translate(${x} ${y}) scale(${(flip?-1:1)*s} ${s})">${character(id,ST(st))}</g>`;
 return FONT+`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><g transform="scale(${W/1080} ${W/1080}) translate(0 ${-(o.bgy||620)})">${background(o.bg||'room',o.tint||'night',2,2)}</g>
 <rect width="${W}" height="${H}" fill="rgba(0,0,0,.18)"/>
 ${(o.chars||[]).map(c=>g(c.x,c.y,c.s,c.c,c,c.flip)).join('')}
 <path d="M0 0 L${W*.56} 0 L${W*.47} ${H} L0 ${H}Z" fill="rgba(10,10,20,.55)"/>
 <text x="40" y="${H*.26}" font-family="HS" font-weight="700" font-size="92" fill="#FFD54A" stroke="#000" stroke-width="12" style="paint-order:stroke">${o.l1}</text>
 <text x="40" y="${H*.45}" font-family="HS" font-weight="700" font-size="92" fill="#fff" stroke="#000" stroke-width="12" style="paint-order:stroke">${o.l2}</text>
 <text x="40" y="${H*.64}" font-family="HS" font-weight="700" font-size="92" fill="#fff" stroke="#000" stroke-width="12" style="paint-order:stroke">${o.l3||''}</text>
 <rect x="40" y="${H*.74}" width="250" height="84" rx="18" fill="#E11D48" stroke="#000" stroke-width="5"/><text x="165" y="${H*.74+60}" text-anchor="middle" font-family="HS" font-weight="700" font-size="52" fill="#fff">${o.badge}</text>
 <g transform="translate(${W-95} 95)">${emblem(70)}</g></svg>`}
function cover(o){ // vertical 1080x1920 Shorts/Reels cover = first frame of the video
 const W=1080,H=1920;const g=(x,y,s,id,st,flip)=>`<g transform="translate(${x} ${y}) scale(${(flip?-1:1)*s} ${s})">${character(id,ST(st))}</g>`;
 return FONT+`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${background(o.bg||'room',o.tint||'night',2,2)}
 <rect width="${W}" height="${H}" fill="rgba(0,0,0,.15)"/>
 ${(o.chars||[]).map(c=>g(c.x,c.y,c.s,c.c,c,c.flip)).join('')}
 <defs><linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(0,0,0,.85)"/><stop offset="1" stop-color="rgba(0,0,0,0)"/></linearGradient></defs>
 <rect width="${W}" height="820" fill="url(#tg)"/>
 <text x="540" y="250" text-anchor="middle" font-family="HS" font-weight="700" font-size="118" fill="#FFD54A" stroke="#000" stroke-width="16" style="paint-order:stroke">${o.l1}</text>
 <text x="540" y="400" text-anchor="middle" font-family="HS" font-weight="700" font-size="118" fill="#fff" stroke="#000" stroke-width="16" style="paint-order:stroke">${o.l2}</text>
 <text x="540" y="550" text-anchor="middle" font-family="HS" font-weight="700" font-size="104" fill="#fff" stroke="#000" stroke-width="16" style="paint-order:stroke">${o.l3||''}</text>
 <rect x="390" y="610" width="300" height="96" rx="22" fill="#E11D48" stroke="#000" stroke-width="6"/><text x="540" y="680" text-anchor="middle" font-family="HS" font-weight="700" font-size="60" fill="#fff">${o.badge}</text>
 <rect x="0" y="1660" width="${W}" height="260" fill="rgba(0,0,0,.6)"/><text x="540" y="1790" text-anchor="middle" font-family="HS" font-weight="700" font-size="76" fill="#FFD54A">${o.series||'দূর পরবাসে ✈ প্রবাসীর গল্প'}</text>
 <g transform="translate(${W-110} 110)">${emblem(80)}</g></svg>`}
