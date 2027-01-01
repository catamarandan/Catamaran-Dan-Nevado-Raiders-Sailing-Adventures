import {assess,economics,reviewCase,recordOutcome} from './resilience-data.mjs';
const $=id=>document.getElementById(id);
const forms=['evidence','economics','review','outcome'];
let current=null, alternative=null;
const fields=id=>Object.fromEntries(new FormData($(id)));
const show=(id,entries)=>{
  const region=$(id);region.replaceChildren();
  for(const [name,value] of entries){const p=document.createElement('p');const strong=document.createElement('strong');strong.textContent=name+': ';p.append(strong,document.createTextNode(String(value)));region.append(p);}
  region.hidden=false;
};
const msg=(s,error=false)=>{$('message').textContent=s;$('message').classList.toggle('error',error);};
const fmt=n=>n===null?'Not available':new Intl.NumberFormat('en',{maximumFractionDigits:3}).format(n);
function reset(clear=true){
  current=null;alternative=null;
  for(const id of ['assessment','economic-result','review-result','outcome-result']){$(id).hidden=true;$(id).replaceChildren();}
  for(const id of ['economic-fields','review-fields','outcome-fields','export'])$(id).disabled=true;
  if(clear)for(const id of forms)$(id).reset();
}
function attach(id,fn){
  $(id).addEventListener('submit',ev=>{ev.preventDefault();try{fn(fields(id));}catch(e){msg(e.message,true);}});
}
attach('evidence',data=>{
  const next=assess({...data,comparable:$( 'evidence').elements.comparable.checked});
  reset(false);current=next;
  show('assessment',[['Case',current.caseId],['Evidence',current.evidence.note],['Observed change',current.evidence.delta===null?'Not available':fmt(current.evidence.delta)+' '+current.evidence.unit],['Likelihood / consequence / confidence',[current.risk.likelihood,current.risk.severity,current.risk.confidence].join(' / ')],['Review priority',current.risk.priority],['Status','Unreviewed example']]);
  $('economic-fields').disabled=false;$('review-fields').disabled=false;$('export').disabled=false;msg('Evidence evaluated. Optional economics or review may follow.');
});
attach('economics',data=>{
  if(!current || current.status!=='unreviewed')throw new Error('Create a new unreviewed case before changing an alternative.');
  alternative=economics(data);
  show('economic-result',[['Alternative',alternative.option],['PV cost',fmt(alternative.pvCost)+' '+alternative.currency],['PV benefit',fmt(alternative.pvBenefit)+' '+alternative.currency],['NPV',fmt(alternative.npv)+' '+alternative.currency],['Benefit-cost ratio',alternative.bcr===null?'Undefined (zero cost)':fmt(alternative.bcr)],['Constraints',alternative.nonmonetary],['Decision','Exploratory calculation; no automatic recommendation or authorization.']]);msg('Alternative calculated.');
});
attach('review',data=>{
  current=reviewCase(current,data);$('review-fields').disabled=true;$('economic-fields').disabled=true;$('outcome-fields').disabled=false;
  show('review-result',[['Disposition',current.review.choice],['Rationale',current.review.rationale],['Authority',current.review.authority]]);msg('Illustrative review recorded.');
});
attach('outcome',data=>{
  current=recordOutcome(current,{...data,comparable:$('outcome').elements.comparable.checked});$('outcome-fields').disabled=true;
  show('outcome-result',[['Change from observed value',current.outcome.change===null?'Not comparable':fmt(current.outcome.change)+' '+current.outcome.unit],['Notes',current.outcome.notes],['Interpretation',current.outcome.interpretation]]);msg('Follow-up recorded. Export or start a new case.');
});
$('reset').addEventListener('click',()=>{reset();msg('Session cleared.');});
$('export').addEventListener('click',()=>{
  if(!current)return;
  const blob=new Blob([JSON.stringify({notice:'Exploratory prototype. Not an authorized operational or scientific finding.',case:current,alternative},null,2)],{type:'application/json'});
  const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download='groan-pilot-case.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);msg('Case export created locally.');
});
function fill(id,values){for(const [key,value] of Object.entries(values)){const input=$(id).elements[key];if(input.type==='checkbox')input.checked=value;else input.value=value;}}
$('demo').addEventListener('click',()=>{
 reset();
 fill('evidence',{caseId:'DEMO-1',site:'Illustrative reef',domain:'reef',hazard:'Visible bleaching follow-up',kind:'observation',observedOn:'2026-12-31',indicator:'Surveyed colonies with visible bleaching',unit:'%',source:'Synthetic example, not field data',method:'Illustrative matched survey v1',value:'20',baseline:'10',baselineOn:'2026-12-01',direction:'increase',threshold:'5',comparable:true,likelihood:'medium',severity:'high',confidence:'medium',owner:'Reef research reviewer',treatment:'investigate',riskNotes:'Hypothetical change; verify sampling effort and recent exposure.'});
 fill('economics',{baseline:'No additional action',option:'Illustrative water-quality pilot',currency:'USD (constant prices)',years:'5',rate:'3',upfront:'10000',annualCost:'4000',annualBenefit:'6000',assumptions:'Invented costs and benefits; vary assumptions before any interpretation.',nonmonetary:'Ecological effectiveness and community effects unresolved.'});
 fill('review',{reviewedOn:'2026-12-31',choice:'seek-evidence',rationale:'Seek another matched observation and expert review.'});
 fill('outcome',{observedOn:'2027-01-14',method:'Illustrative matched survey v1',value:'15',comparable:true,notes:'Synthetic follow-up, no intervention attribution.'});
 msg('Example loaded. Select Evaluate evidence to begin.');
});

// Enable intake only after submit handlers are bound.
$('evidence-fields').disabled=false;
