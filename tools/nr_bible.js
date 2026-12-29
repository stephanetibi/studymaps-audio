// 29 Dec 2026: Bible verses with NaturalReader (after nr_helpers.js). Texts: tts_text/bible/<name>.txt, made by the Mac's 00_StudyMap_Toolkit/audio/verse_audio.py batches.
//   eval(nr_helpers.js); eval(nr_bible.js); bible(['GenEN1229',2],['GenFR1229',19])   bstat()
// Voices chosen by Stephane: EN Christopher (no prompt), FR Alnilam, AR Charon.
// 29 Dec 2026: an earlier prompt with 'voix posee' made about 1 verse in 20 drag at half speed; this one keeps an even pace (tested on 22 verses)
PROMPT.bFR='Lis ce texte de la Bible en français de France, comme un livre audio : lecture fluide et vivante, au rythme naturel de la parole, régulier du début à la fin, sans traîner et sans longues pauses.';
// for verses that drag with bFR (the same text and prompt always give the same recording): BV.FR[2]='bFR2'
PROMPT.bFR2='Lis en français de France, d’une voix naturelle et chaleureuse, au rythme d’une conversation.';
PROMPT.bAR='Read this Bible text in formal Standard Arabic, as a narrator: calm, clear and warm, natural pace, not theatrical. Pronounce every written vowel and case ending exactly as marked.';
window.BV={EN:['Christopher',null,null,''],FR:['Alnilam','French (France)','bFR','(fr-FR)'],AR:['Charon','Arabic','bAR','(ar-XA)']};
window.getT=async n=>{const r=await fetch('https://raw.githubusercontent.com/stephanetibi/studymaps-audio/main/tts_text/bible/'+n+'.txt',{cache:'no-store'});if(!r.ok)throw Error('text '+r.status);return (await r.text()).trim()};
window.rows=()=>[...document.querySelectorAll('mat-list-item,.mat-list-item,.mat-mdc-list-item')].filter(vis);
window.pick2=async(who,lang)=>{await closeAll();addBtn().click();await until(()=>document.querySelector('textarea.cn-script'),15000,'ta');await sleep(700);await until(()=>btn(/^Change$/).length,5000,'change');btn(/^Change$/)[0].click();await sleep(1500);
 if(!lang){btn(/^My Voices$/)[0].click();await sleep(1500)}else{btn(/^All Voices$/)[0].click();await sleep(1200);
  const tr=[...document.querySelectorAll('*')].filter(e=>vis(e)&&!e.children.length&&/^(ar|fr|en|he)([- ][A-Za-z() ]+)?$/.test(e.textContent.trim())).pop();if(!tr)throw Error('no lang button');tr.click();await sleep(1200);
  const o=[...document.querySelectorAll('.cdk-overlay-pane *')].filter(e=>vis(e)&&!e.children.length&&e.textContent.trim()==lang)[0];if(!o)throw Error('no lang option');o.click();await sleep(2000)}
 const r=await until(()=>rows().find(e=>e.innerText.split('\n')[0].trim().startsWith(who)),8000,'no row '+who);r.scrollIntoView({block:'center'});await sleep(400);['mouseenter','mouseover','mousemove'].forEach(t=>r.dispatchEvent(new MouseEvent(t,{bubbles:t!='mouseenter'})));await sleep(700);
 const u=[...r.querySelectorAll('button')].find(b=>b.innerText.trim()=='Use');if(!u)throw Error('no Use');u.click();await sleep(1500);if(!document.body.innerText.includes('Speaker 1 \u00b7 '+who))throw Error('voice not set')};
window.nrBatchP=window.nrBatchP||nrBatch;                                                     // with the prompt check
window.nrBatchN=window.nrBatchN||(0,eval)('('+nrBatchP.toString().replace(/if\(!\/Active\/\.test\([^;]*;/,'')+')');   // Christopher has no prompt
window.bible=async(...S)=>{Q.stop=false;Q.done=[];Q.err=[];for(const [run,B] of S){if(Q.stop)break;const L=run.slice(3,5),[who,lang,pr,tag]=BV[L];
 for(let i=0;;i++){try{await pick2(who,lang);if(pr)await setPr(pr);break}catch(e){Q.err.push(['voice '+run,e.message]);if(i>3){Q.stop=true;return}await sleep(3000)}}
 window.CFG={dir:'',pre:'',voice:who,lang:tag};window.nrBatch=pr?nrBatchP:nrBatchN;
 const A=typeof B=='number'?Array.from({length:B},(_,i)=>i+1):B;await list(A.map(n=>run+'B'+String(n).padStart(2,'0')))}Q.stop=true};
window.bstat=()=>JSON.stringify([new Date().toTimeString().slice(0,8),Q.cur,Q.stop?'stopped':'running',Q.done,Q.err]);
