const input=document.querySelector('#release-search');
const filter=document.querySelector('#release-filter');
const cards=[...document.querySelectorAll('.release-card')];
const count=document.querySelector('#release-count');
const empty=document.querySelector('#no-releases');
const countLabel={ru:'найдено версий',en:'versions found',es:'versiones encontradas','zh-CN':'个版本','pt-BR':'versões encontradas',de:'Versionen gefunden',fr:'versions trouvées',ja:'件のバージョン',ko:'개 버전',it:'versioni trovate'}[document.documentElement.lang]||'versions found';
function update(){
  const term=(input.value||'').trim().toLocaleLowerCase();
  const mode=filter.value;
  let visible=0;
  for(const card of cards){
    const notes=card.querySelector('.release-notes pre')?.textContent||'';
    const matchesText=!term||(card.dataset.search+' '+notes.toLocaleLowerCase()).includes(term);
    const matchesType=mode==='all'||card.dataset.assets===mode;
    card.hidden=!(matchesText&&matchesType);
    if(!card.hidden)visible++;
  }
  count.textContent=`${visible} / ${cards.length} ${countLabel}`;
  empty.hidden=visible!==0;
}
input.addEventListener('input',update);
filter.addEventListener('change',update);
update();
