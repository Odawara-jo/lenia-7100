"""Summarize sampled Lenia fields and render the primary experiment grid."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np
from scipy.ndimage import map_coordinates, shift

angles = np.arange(-30, 31, 2)
window_size = 60
axis = np.arange(window_size) - (window_size - 1) / 2
yy, xx = np.meshgrid(axis, axis, indexing='ij')
radians = np.radians(angles)[:, None, None]
coordinates = np.array([
    np.cos(radians) * yy + np.sin(radians) * xx,
    np.cos(radians) * xx - np.sin(radians) * yy,
]) + (window_size - 1) / 2

def summarize(data):
    size = data['size']
    factor = data.get('resolutionFactor', 1)
    result = {k: data[k] for k in ('size', 'start', 'dwell', 'method')}
    result['resolution_factor'] = factor
    mass = np.array([sum(frame[1::2]) for frame in data['frames']])
    result.update(final_mass=float(mass[-1])/factor**2, samples=len(mass))
    if not np.any(mass):
        return dict(result, outcome='extinct')
    if np.any(mass == 0):
        return dict(result, outcome='other')
    wave = np.exp(2j * np.pi * np.arange(size) / size)
    centers, concentration, fields = [], [], []
    for cells, total in zip(data['frames'], mass):
        values = np.array(cells[1::2])
        y, x = divmod(np.array(cells[::2], dtype=int), size)
        moments = np.array([wave[x] @ values, wave[y] @ values])
        cx, cy = np.angle(moments) * size / (2 * np.pi)
        centers.append([cx, cy])
        concentration.append(min(abs(moments)) / total)
        field = np.zeros((size, size))
        field[y, x] = values
        field = np.roll(field, (size//2-round(cy), size//2-round(cx)), (0,1))
        mid = size//2
        half = 30 * factor
        view = field[mid-half:mid+half, mid-half:mid+half]
        crop = shift(view, (round(cy)-cy, round(cx)-cx), order=1)
        fields.append(crop.reshape(60, factor, 60, factor).mean(axis=(1,3)))
    path = np.unwrap(np.array(centers)*2*np.pi/size, axis=0)*size/(2*np.pi)
    span = np.ptp(path, axis=0)/factor
    result.update(span_x=float(span[0]), span_y=float(span[1]), concentration_min=float(min(concentration)))
    gains, changes, scores = [], [], []
    if min(concentration) >= .80:
        for a,b in zip(fields,fields[1:]):
            candidates = map_coordinates(a,coordinates,order=1)
            norms = np.linalg.norm(candidates.reshape(len(angles),-1),axis=1)*np.linalg.norm(b)
            similarity = np.einsum('iyx,yx->i',candidates,b)/np.maximum(norms,1e-12)
            i = int(np.argmax(similarity))
            changes.append(int(angles[i])); gains.append(similarity[i]-similarity[len(angles)//2]); scores.append(similarity[i])
    if changes:
        changes=np.asarray(changes)
        result.update(angle=float(np.median(changes)), gain=float(np.median(gains)), similarity=float(np.median(scores)),
                      ccw_fraction=float(np.mean(changes>0)),cw_fraction=float(np.mean(changes<0)))
    result['outcome'] = classify(result)
    return result

def classify(row, span=4, gain=.01):
    if row.get('final_mass') == 0:
        return 'extinct'
    if max(row.get('span_x',999),row.get('span_y',999)) <= span and row.get('gain',0)>=gain and abs(row.get('angle',0))>=2:
        if row['ccw_fraction']>=.80:return 'ccw'
        if row['cw_fraction']>=.80:return 'cw'
    return 'other'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('runs',type=Path)
    parser.add_argument('outputs',type=Path)
    args=parser.parse_args()
    args.outputs.mkdir(parents=True,exist_ok=True)
    rows=sorted((summarize(json.loads(p.read_text())) for p in args.runs.glob('run-*.json')), key=lambda a:(a['size'],a['method'],a['start'],a['dwell']))
    fields=list(dict.fromkeys(k for row in rows for k in row))
    with (args.outputs/'results.csv').open('w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    primary=[x for x in rows if x['size']==128 and x['method']=='nearest']
    status=json.dumps({'n':len(rows),'primary':dict(Counter(x['outcome'] for x in primary)),
        'primary_sensitivity':[{'span':span,'gain':gain,'counts':dict(Counter(classify(x,span,gain) for x in primary))}
                               for span,gain in [(3,.015),(4,.010),(5,.005)]]},indent=2)
    (args.outputs/'summary.json').write_text(status+'\n')
    print(status,flush=True)
    if len(primary)!=96:return
    starts=sorted({x['start'] for x in primary})
    dwells=sorted({x['dwell'] for x in primary})
    codes={'extinct':0,'other':1,'cw':2,'ccw':3}
    color=['#4b5563','#e9eef5','#c56b24','#147e8e']
    matrix=np.zeros((len(starts),len(dwells)))
    for x in primary:
        matrix[starts.index(x['start']),dwells.index(x['dwell'])]=codes[x['outcome']]
    fig,ax=plt.subplots(figsize=(7.45,5.6),layout='constrained')
    ax.imshow(matrix,cmap=ListedColormap(color),vmin=-.5,vmax=3.5,aspect='auto')
    ax.set_xticks(range(len(dwells)),dwells)
    ax.set_yticks(range(len(starts)),starts)
    ax.set_xlabel('Steps between successive enlargement operations')
    ax.set_ylabel('Steps before the first enlargement')
    ax.set_xticks(np.arange(-.5,len(dwells),1),minor=True)
    ax.set_yticks(np.arange(-.5,len(starts),1),minor=True)
    ax.grid(which='minor',color='white',linewidth=1)
    ax.tick_params(which='minor',length=0)
    ax.spines[:].set_visible(False)
    labels=['Extinct','Other surviving behavior','Clockwise rotation','Counterclockwise rotation']
    ax.legend(handles=[Patch(facecolor=c,label=l) for c,l in zip(color,labels)],loc='lower center',bbox_to_anchor=(.5,1.015),
              frameon=False,ncol=2,fontsize=9)
    for ext in ['png','pdf']:
        fig.savefig(args.outputs/f'protocol-map.{ext}',dpi=240)

if __name__=='__main__':
    main()
