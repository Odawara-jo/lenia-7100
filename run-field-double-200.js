const fs = require('node:fs');
const path = require('node:path');
const [upstream, seedFile, destination, mode] = process.argv.slice(2);
if (!destination) throw new Error('Usage: node run-field-double-200.js upstream seed.txt output.json [control]');
const root = path.join(upstream, 'JavaScript') + path.sep;
const html = fs.readFileSync(root+'Lenia.html','utf8');
const source = [...html.matchAll(/<script>([\s\S]*?)<\/script>/gi)].slice(1).map(m=>m[1]).join('\n');
const gif = fs.readFileSync(root+'libs/jsgif/GIFEncoder.js','utf8');
const verify = new Function('rule','size','steps','changeStep','control',gif+'\n'+source+`
F_SIZE = size;
field = InitArray();
fieldOld = InitArray();
fieldTx = InitArray();
fieldIm = InitArray();
kernel = InitArray();
kernelRe = InitArray();
kernelIm = InitArray();
neigh = InitArray();
neighRe = InitArray();
neighIm = InitArray();
delta = InitArray();
const parsed = ParseRule(rule);
NS = parsed.NS; TS = parsed.TS; delta_c = parsed.delta_c; delta_w = parsed.delta_w; layerID=parsed.ruleL; coreID=parsed.ruleC; deltaID=parsed.ruleD; kernel_B=parsed.kernel_B; kernel_E=parsed.kernel_E;
const seed = ToCellArray(rule.split(';cells=')[1]);
AddCellArray(seed,Math.floor((size-seed.w)/2),Math.floor((size-seed.h)/2),0,0,1,0,0);
CalcKernel();
CalcMoments = function(){};
const frames=[];
function capture(stage,step,stride,hold) {
    const cells=[];
    for(let y=0;y<size;y++) for(let x=0;x<size;x++){
        const v=field[y][x];
        if(v>0)cells.push(y*size+x,v);
    }
    frames.push({stage,step,stride,hold,NS,TS,cells});
}
capture('before',0,1,900);
for(let i=1;i<=changeStep;i++){
    NextGen();
    capture('before',i,1,i===changeStep?650:95);
}
if (!control) TransformField(0,0,2,0,0);
capture('event',changeStep,0,1150);
for(let i=1;i<=steps;i++){
    NextGen();
    if(i<=1000 && i%25===0) capture('after',i+changeStep,25,65);
    if(i>1000 && i<15500 && i%250===0) capture('after',i+changeStep,250,65);
    if(i>=15500 && i<=18000 && (i-15500)%10===0) capture('after',i+changeStep,10,65);
    if(i>=32000 && i<=33000 && i%10===0) capture('after',i+changeStep,10,65);
    if(i>=44000 && i<=45000 && i%10===0) capture('after',i+changeStep,10,65);
    if(i>=49000 && i<=50000 && i%10===0) capture('after',i+changeStep,10,65);
}
return {size,frames,parsed};

`);

const rule = fs.readFileSync(seedFile, 'utf8').trim();
const result = verify(rule, 128, 50000, 200, mode === "control");
fs.writeFileSync(destination, JSON.stringify(result));
