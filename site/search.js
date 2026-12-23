const searchBox=document.querySelector('#search');
const results=document.querySelector('#results');
const menu=document.querySelector('#menu');
const sidebar=document.querySelector('#sidebar');
menu.addEventListener('click',()=>{const open=sidebar.classList.toggle('open');menu.setAttribute('aria-expanded',String(open))});
let index=[];
fetch(window.SITE_PREFIX+'assets/search-index.json').then(r=>r.json()).then(data=>{index=data;if(searchBox.value)runSearch()});
function runSearch(){const query=searchBox.value.trim().toLocaleLowerCase();if(!query){results.hidden=true;results.replaceChildren();return}const words=query.split(/\s+/);const ranked=index.map(page=>{const title=page.title.toLocaleLowerCase(),body=page.text.toLocaleLowerCase();if(!words.every(w=>title.includes(w)||body.includes(w)))return null;return{page,score:words.reduce((n,w)=>n+(title.includes(w)?5:0)+(body.includes(w)?1:0),0)}}).filter(Boolean).sort((a,b)=>b.score-a.score).slice(0,30);results.replaceChildren();const heading=document.createElement('h2');heading.textContent=`Search results (${ranked.length}${ranked.length===30?'+':''})`;results.append(heading);const list=document.createElement('ul');for(const {page} of ranked){const row=document.createElement('li');const link=document.createElement('a');link.href=window.SITE_PREFIX+page.url;link.textContent=page.title;const meta=document.createElement('span');meta.textContent=page.section;row.append(link,meta);list.append(row)}results.append(list);results.hidden=false}
searchBox.addEventListener('input',runSearch);
