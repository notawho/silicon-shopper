// Versioned, portable experiment records. No participant names or contact details.
const Kit = (() => {
  const schema = 'launch-rehearsal/field-kit-1';
  const outcomes = ['unassigned', 'pending', 'completed', 'did_not_complete'];
  function fieldsMatch(value, keys){
    return value !== null && typeof value === 'object' && !Array.isArray(value) &&
      Object.keys(value).length===keys.length && keys.every(key=>Object.hasOwn(value,key));
  }
  function validate(k) {
    if (!fieldsMatch(k,['schema','created','forecast','rows','window','brief']) || typeof k.created !== 'string' || k.created.length>40 || k.schema !== schema || !Array.isArray(k.rows) || k.rows.length < 2 ||
        k.rows.length > 2000 || k.rows.length % 2 || !Number.isFinite(Date.parse(k.created)) ||
        !['A','B','Uncertain'].includes(k.forecast)) throw Error('Unrecognized experiment file.');
    const required = ['audience','metric','decision','product','alternative','moment','A','B'];
    if(!fieldsMatch(k.brief,required)) throw Error('Invalid brief fields.');
    for (const s of [...required.map(key => k.brief?.[key]), k.window]) {
      if (typeof s !== 'string' || !s.trim() || s.length > 5000) throw Error('Complete the brief and observation window (maximum 5,000 characters per field).');
    }
    if(k.brief.A.trim() === k.brief.B.trim()) throw Error('Describe two different versions.');
    let a = 0;
    k.rows.forEach((r,i) => {
      if(!fieldsMatch(r,['id','arm','status']) || r.id !== i+1 || !['A','B'].includes(r.arm) || !outcomes.includes(r.status)) throw Error('Invalid assignment or outcome.');
      a += Number(r.arm === 'A');
    });
    if(a !== k.rows.length/2) throw Error('Assignment counts must balance.');
    return k;
  }
  function make(brief, perArm, window, forecast) {
    if (!Number.isInteger(perArm) || perArm < 1 || perArm > 1000) throw Error('Choose 1 to 1,000 participants per version.');
    const arms = Array.from({length:perArm*2}, (_,i)=>i<perArm?'A':'B');
    for(let i=arms.length-1; i>0; i--){
      // Rejection sampling avoids bias from taking a random integer modulo i+1.
      const limit=2**32-(2**32%(i+1));
      let random;
      do {random=crypto.getRandomValues(new Uint32Array(1))[0]} while(random>=limit);
      const j=random%(i+1);
      [arms[i],arms[j]]=[arms[j],arms[i]];
    }
    return validate({schema,brief:{...brief},created:new Date().toISOString(),window,forecast,
      rows:arms.map((arm,i)=>({id:i+1,arm,status:'unassigned'}))});
  }
  function counts(k,arm){
    const rows=k.rows.filter(r=>r.arm===arm);
    const assigned=rows.filter(r=>r.status!=='unassigned').length;
    const yes=rows.filter(r=>r.status==='completed').length;
    const pending=rows.filter(r=>r.status==='pending').length;
    return {assigned,yes,pending,no:assigned-pending-yes};
  }
  return {validate,make,counts};
})();
