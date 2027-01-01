// GROAN shared management services: deterministic exploratory pilot, not validated rules.
export const VERSION = 'rev9-pilot-1';
const enumValue = (x, allowed, label) => {
  if (!allowed.includes(x)) throw new Error('Select a valid '+label+'.');
  return x;
};
const required = (x, label) => {
  if (typeof x !== 'string' || !x.trim() || x.length > 500) throw new Error(label+' is required (maximum 500 characters).');
  return x.trim();
};
export function number(x, label, min=-Infinity, max=Infinity) {
  if (!(typeof x==='number' || (typeof x==='string' && x.trim()))) throw new Error(label+' is required.');
  const n = Number(x);
  if (!Number.isFinite(n) || n<min || n>max) throw new Error(label+' is outside the permitted range.');
  return n;
}
const optional = (x,label) => x === '' || x == null ? null : number(x,label);
const date = (x,label) => {
  if(typeof x!=='string' || !/^\d{4}-\d{2}-\d{2}$/.test(x)) throw new Error(label+' must be a calendar date.');
  const d=new Date(x+'T00:00:00Z');
  if(!Number.isFinite(d.getTime()) || d.toISOString().slice(0,10)!==x) throw new Error(label+' is invalid.');
  return x;
};
export function assess(input) {
  const domain=enumValue(input.domain,['reef','seagrass','mangrove','freshwater','forest','other'],'ecosystem');
  const kind=enumValue(input.kind,['observation','forecast'],'evidence type');
  const baseline=optional(input.baseline,'Baseline');
  const value=optional(input.value,'Observed or forecast value');
  const observedOn=date(input.observedOn,'Evidence date');
  const baselineOn=baseline===null?null:date(input.baselineOn,'Baseline date');
  if(baselineOn && baselineOn>observedOn) throw new Error('Baseline must not follow the evidence date.');
  const comparable=kind==='observation' && input.comparable===true && baseline!==null && value!==null;
  const unit=required(input.unit,'Unit');
  const direction=enumValue(input.direction,['increase','decrease','either'],'adverse direction');
  const threshold=optional(input.threshold,'Review threshold');
  if(threshold!==null && threshold<=0) throw new Error('A review threshold must be positive.');
  const delta=comparable?value-baseline:null;
  const signed=delta===null?null:direction==='decrease'?-delta:direction==='increase'?delta:Math.abs(delta);
  const triggered=signed===null||threshold===null?null:signed>=threshold;
  const likelihood=enumValue(input.likelihood,['unknown','low','medium','high'],'likelihood');
  const severity=enumValue(input.severity,['unknown','low','medium','high'],'consequence');
  const confidence=enumValue(input.confidence,['unknown','low','medium','high'],'confidence');
  const riskNotes=required(input.riskNotes,'Risk rationale');
  const priority=severity==='high'?'Specialist review recommended (high consequence)':
    likelihood==='unknown'||severity==='unknown'||confidence==='unknown'||confidence==='low'?'Evidence review needed':
    likelihood==='high'&&severity==='medium'?'Priority review suggested':'Routine review suggested';
  return {
    version:VERSION, caseId:required(input.caseId,'Case ID'), domain,
    evidence:{kind,site:required(input.site,'Site alias'),hazard:required(input.hazard,'Hazard or research question'),indicator:required(input.indicator,'Indicator'),unit,observedOn,source:required(input.source,'Evidence reference'),method:required(input.method,'Method / protocol'),value,baseline,baselineOn,comparable,delta,threshold,direction,triggered,
      note:kind==='forecast'?'Forecast only; not a local observation or confirmed incident.':!comparable?'No comparable baseline measurement.':threshold===null?'Comparable change; no review threshold specified.':triggered?'Exploratory threshold met; qualified review is needed.':'Exploratory threshold not met; this does not establish absence of harm.'},
    risk:{likelihood,severity,confidence,rationale:riskNotes,priority,owner:required(input.owner,'Review role'),treatment:enumValue(input.treatment,['investigate','avoid','mitigate','accept','defer'],'proposed treatment')},
    status:'unreviewed', review:null, outcome:null
  };
}
export function economics(input) {
  const years=number(input.years,'Horizon',1,100);
  if(!Number.isInteger(years)) throw new Error('Horizon must be a whole number of years.');
  const rate=number(input.rate,'Discount rate',0,100)/100;
  const upfront=number(input.upfront,'Upfront incremental cost',0);
  const annualCost=number(input.annualCost,'Annual incremental cost',0);
  const annualBenefit=number(input.annualBenefit,'Annual incremental benefit',0);
  let pvCost=upfront,pvBenefit=0;
  for(let y=1;y<=years;y++){const factor=(1+rate)**y;pvCost+=annualCost/factor;pvBenefit+=annualBenefit/factor;}
  if(!Number.isFinite(pvCost)||!Number.isFinite(pvBenefit)||(pvCost>0&&!Number.isFinite(pvBenefit/pvCost))) throw new Error('Economic figures exceed calculation limits.');
  return {baseline:required(input.baseline,'Counterfactual'),option:required(input.option,'Alternative'),currency:required(input.currency,'Currency'),years,rate,upfront,annualCost,annualBenefit,pvCost,pvBenefit,npv:pvBenefit-pvCost,bcr:pvCost>0?pvBenefit/pvCost:null,nonmonetary:required(input.nonmonetary,'Nonmonetary effects and constraints'),assumptions:required(input.assumptions,'Assumptions')};
}
export function reviewCase(record,input) {
  if(!record || record.status!=='unreviewed') throw new Error('Start an unreviewed case first.');
  const choice=enumValue(input.choice,['seek-evidence','defer','consider-option','close-no-action'],'review disposition');
  const reviewedOn=date(input.reviewedOn,'Review date');
  if(reviewedOn<record.evidence.observedOn) throw new Error('Review cannot precede the evidence date.');
  return {...record,status:'review-recorded',review:{choice,rationale:required(input.rationale,'Review rationale'),reviewedOn,authority:'Illustrative local review only; not authorization.'}};
}
export function recordOutcome(record,input) {
  if(!record || record.status!=='review-recorded') throw new Error('Record an illustrative review before a follow-up.');
  const observedOn=date(input.observedOn,'Follow-up date');
  if(observedOn<record.evidence.observedOn || observedOn<record.review.reviewedOn) throw new Error('Follow-up cannot precede evidence or review.');
  const method=required(input.method,'Follow-up method');
  const value=optional(input.value,'Follow-up value');
  const comparable=input.comparable===true && method===record.evidence.method && record.evidence.kind==='observation' && record.evidence.value!==null && value!==null;
  return {...record,status:'follow-up-recorded', outcome:{observedOn,method,value,unit:record.evidence.unit,comparable,change:comparable?value-record.evidence.value:null,notes:required(input.notes,'Outcome notes'),interpretation:'Descriptive comparison only; no attribution to an intervention.'}};
}
