import React from 'react';
import {AbsoluteFill, Sequence, OffthreadVideo, Img, staticFile, useCurrentFrame, interpolate, continueRender, delayRender} from 'remotion';

const INTER = 'InterLocal';
if (typeof document !== 'undefined') {
  const h = delayRender('fonte-reel');
  new FontFace(INTER, `url(${staticFile('fontes/inter.woff2')})`, {weight: '100 900'}).load()
    .then((ff) => { (document.fonts as any).add(ff); continueRender(h); });
}

type Item = {img: string; txt: string};
type Rodada = {s: number; e: number; nome?: string; dia: Item[]; semana: Item[]; mes: Item[]};
type Seg = {src: string; from: number; start: number; dur: number};
type Cap = {s: number; e: number; t: string; y?: number};
export type ReelProps = {durationInFrames: number; segs: Seg[]; titulo?: {s: number; e: number; t: string}; rodadas: Rodada[]; caps: Cap[]; tops?: number[]};

const SOMBRA = '0 2px 10px rgba(0,0,0,0.35)';
const txt = (size: number, peso = 500): React.CSSProperties => ({fontFamily: INTER, fontWeight: peso, fontSize: size, color: 'white', textAlign: 'center', textShadow: SOMBRA, lineHeight: 1.12});

const Linha: React.FC<{titulo: string; itens: Item[]; top: number}> = ({titulo, itens, top}) => (
  <div style={{position: 'absolute', top, left: 0, width: '100%'}}>
    <div style={{...txt(62, 500), letterSpacing: -0.5}}>{titulo}</div>
    <div style={{display: 'flex', justifyContent: 'center', gap: 40, marginTop: 12}}>
      {itens.map((it, i) => (
        <div key={i} style={{width: 260, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
          <Img src={staticFile(it.img)} style={{width: 200, height: 200, objectFit: 'cover', borderRadius: 4}} />
          <div style={{...txt(31, 500), marginTop: 8, width: 260}}>{it.txt}</div>
        </div>
      ))}
    </div>
  </div>
);

const Grade: React.FC<{r: Rodada; tops?: number[]}> = ({r, tops = [290, 950, 1350]}) => {
  const f = useCurrentFrame();
  const op = interpolate(f, [0, 3], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: op}}>
      {r.nome && <div style={{position: 'absolute', top: 228, width: '100%', ...txt(34, 400), opacity: 0.9}}>{r.nome}</div>}
      <Linha titulo="todo dia" itens={r.dia} top={tops[0]} />
      <Linha titulo="uma vez por semana" itens={r.semana} top={tops[1]} />
      <Linha titulo="uma vez por mês" itens={r.mes} top={tops[2]} />
    </AbsoluteFill>
  );
};

export const Reel: React.FC<{data: ReelProps}> = ({data}) => (
  <AbsoluteFill style={{background: 'black'}}>
    {data.segs.map((s, i) => (
      <Sequence key={'v' + i} from={s.start} durationInFrames={s.dur}>
        <OffthreadVideo src={staticFile(s.src)} startFrom={s.from} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </Sequence>
    ))}
    {data.titulo && (
      <Sequence from={data.titulo.s} durationInFrames={data.titulo.e - data.titulo.s}>
        <div style={{position: 'absolute', top: 95, left: 90, right: 90, ...txt(48, 600)}}>{data.titulo.t}</div>
      </Sequence>
    )}
    {data.rodadas.map((r, i) => (
      <Sequence key={'r' + i} from={r.s} durationInFrames={r.e - r.s}><Grade r={r} tops={data.tops} /></Sequence>
    ))}
    {data.caps.map((c, i) => (
      <Sequence key={'c' + i} from={c.s} durationInFrames={c.e - c.s}>
        <div style={{position: 'absolute', top: c.y ?? 1450, left: 110, right: 110, ...txt(58, 500)}}>{c.t}</div>
      </Sequence>
    ))}
  </AbsoluteFill>
);
