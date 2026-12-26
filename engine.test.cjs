const test = require('node:test');
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const source = readFileSync(__dirname+'/index.html','utf8')
    .split('// ENGINE START')[1].split('// ENGINE END')[0];
const {schedule,exactSeries,sampleSeries}=Function(source+';return {schedule,exactSeries,sampleSeries}')();
const weights=[2.3416977926235916,.5824651505913915];
test('fair series agrees with the binomial distribution',()=>{
    assert.deepEqual(exactSeries(Array(7).fill(.5)),{win:.5,lengths:[.125,.25,.3125,.3125]});
});
test('side swaps conserve probability over diverse matchups',()=>{
    for(let g=-500;g<=500;g+=10)for(const h of [-1,0,1]){
        const a=exactSeries(schedule(g,h,weights)), b=exactSeries(schedule(-g,-h,weights));
        assert(Math.abs(a.win+b.win-1)<1e-12);
        assert(Math.abs(a.lengths.reduce((s,x)=>s+x)-1)<1e-12);
    }
});
test('reproducible Monte Carlo tracks exact probability',()=>{
    const p=schedule(50,-1,weights);
    const trial=sampleSeries(p,42);
    assert.deepEqual(trial,sampleSeries(p,42));
    assert(Math.abs(trial.win-exactSeries(p).win)<.02);
});
