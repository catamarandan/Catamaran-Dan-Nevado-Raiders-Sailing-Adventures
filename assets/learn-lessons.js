
document.addEventListener('DOMContentLoaded',()=>{
 const toggle=document.getElementById('nav-toggle'),links=document.getElementById('nav-links');
 if(toggle&&links)toggle.addEventListener('click',()=>{const open=links.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));});
 document.querySelectorAll('.dropdown>button').forEach(b=>b.addEventListener('click',()=>{const open=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',String(open));}));
 document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.dropdown.open').forEach(d=>{d.classList.remove('open');d.querySelector('button').setAttribute('aria-expanded','false');});});
 document.querySelectorAll('[data-language-choice]').forEach(button=>button.addEventListener('click',()=>{
  const language=button.dataset.languageChoice;document.body.dataset.language=language;
  document.querySelectorAll('[data-language-choice]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 }));
 document.querySelectorAll('.check-answer').forEach(button=>button.addEventListener('click',()=>{
  const card=button.closest('.mcq-card'),choice=card.querySelector('input:checked'),feedback=card.querySelector('.question-feedback');
  if(!choice){feedback.textContent='Choose an answer first. / Elige una respuesta primero.';return;}
  const correct=choice.value===card.dataset.correct;
  feedback.textContent=correct?'Correct. / Correcto.':'Review the answer below. / Revisa la respuesta a continuación.';
  card.querySelector('.answer-key').open=true;
 }));
});
