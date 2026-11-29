const fs = require('node:fs');
const path = require('node:path');
const [repo, seedPath, sizeArg, startArg, dwellArg, target, method='nearest'] = process.argv.slice(2);
const size = Number(sizeArg);
const start = Number(startArg);
const dwell = Number(dwellArg);
if (!repo || !seedPath || !target || ![128,256].includes(size) || ![start,dwell].every(x=>Number.isInteger(x)&&x>=0) || !['nearest','bilinear','fine','fine-control','none','field-only','radius-only','double'].includes(method) || (method.startsWith('fine') && size !== 256)) {
    throw new Error('Usage: node run.js UPSTREAM SEED SIZE START DWELL OUTPUT [METHOD]');
}
const js = path.join(repo,'JavaScript');
const html = fs.readFileSync(path.join(js,'Lenia.html'),'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/gi)].slice(1).map(m=>m[1]).join('\n');
const gif = fs.readFileSync(path.join(js,'libs','jsgif','GIFEncoder.js'),'utf8');
const run = new Function('rule','size','start','dwell','method',gif+'\n'+scripts+`
const fine=method.startsWith('fine');
const outputSize=size;
if(fine)size=128;
function allocate(n) {
    F_SIZE=n;
    field=InitArray();
    fieldOld=InitArray();
    fieldTx=InitArray();
    fieldIm=InitArray();
    kernel=InitArray();
    kernelRe=InitArray();
    kernelIm=InitArray();
    neigh=InitArray();
    neighRe=InitArray();
    neighIm=InitArray();
    delta=InitArray();
}
allocate(size);
const p=ParseRule(rule);
NS=p.NS;TS=p.TS;delta_c=p.delta_c;delta_w=p.delta_w;
layerID=p.ruleL;coreID=p.ruleC;deltaID=p.ruleD;
kernel_B=p.kernel_B;kernel_E=p.kernel_E;isLimitValue=p.LV;
const seed=ToCellArray(rule.split(';cells=')[1]);
AddCellArray(seed,Math.floor((size-seed.w)/2),Math.floor((size-seed.h)/2),0,0,1,0,0);
CalcKernel();
CalcMoments=function(){};
for(let step=0;step<start;step++) NextGen();
if(fine) {
    const old=field;
    const oldSize=size;
    size=outputSize;
    allocate(size);
    for(let y=0;y<size;y++){
        for(let x=0;x<size;x++){
            const a=y>>1,b=x>>1,dy=(y%2)/2,dx=(x%2)/2;
            const an=(a+1)%oldSize,bn=(b+1)%oldSize;
            field[y][x]=(1-dy)*((1-dx)*old[a][b]+dx*old[a][bn])
                       +dy*((1-dx)*old[an][b]+dx*old[an][bn]);
        }
    }
    NS=24;
    CalcKernel();
}
if(method==='field-only'||method==='double') TransformField(0,0,2,0,0);
if(method==='field-only') { NS=12; CalcKernel(); }
if(method==='radius-only') SetKernelSize(24,false);
const ramp=['nearest','bilinear','fine'].includes(method);
const radii=ramp?Array.from({length:12},(_,i)=>(13+i)*(fine?2:1)):[];
for(const radius of radii){
    if(method==='nearest'||fine){
        SetKernelSize(radius,true);
    }else{
        const scale=radius/NS;
        const old=field.map(row=>row.slice());
        const mid=size/2;
        for(let y=0;y<size;y++){
            const sy=(y-mid)/scale+mid, a=Math.floor(sy), dy=sy-a;
            for(let x=0;x<size;x++){
                const sx=(x-mid)/scale+mid, b=Math.floor(sx), dx=sx-b;
                field[y][x]=(1-dy)*((1-dx)*old[a][b]+dx*old[a][b+1])
                          +dy*((1-dx)*old[a+1][b]+dx*old[a+1][b+1]);
            }
        }
        NS=radius;
        CalcKernel();
    }
    if(radius<radii[radii.length-1])for(let step=0;step<dwell;step++) NextGen();
}
const frames=[];
for(let step=1;step<=1600;step++){
    NextGen();
    if(step>=1000 && step%10===0){
        const cells=[];
        for(let y=0;y<size;y++)for(let x=0;x<size;x++){
            const v=field[y][x];
            if(v>0)cells.push(y*size+x,v);
        }
        frames.push(cells);
    }
}
return {size,start,dwell,method,first:1000,stride:10,resolutionFactor:fine?2:1,frames};
`);
const record=run(fs.readFileSync(seedPath,'utf8').trim(),size,start,dwell,method);
fs.writeFileSync(target,JSON.stringify(record));
