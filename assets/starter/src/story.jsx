import React from 'react';
import {Box, INK, Person, reveal} from './studio.jsx';

function Bench({frame}) {
  return <>
    <Box at={[0, 0, -9]} size={[20, 12, 0.3]} color="#edcca8"/>
    <Box at={[-4.6, 1.8, -7]} size={[3.2, 0.17, 1.2]} color="#9b644b"/>
    {[-5.6, -4.6, -3.6].map((x) => <Box key={x} at={[x, 2.3, -6.8]} size={[0.58, 0.85, 0.6]} color="#a68159"/>)}
    <Box at={[0, -2.9, -2]} size={[10.8, 0.4, 2.9]} color="#b87954"/>
    <Box at={[4.9, -3.6, 0]} size={[0.55, 1.3, 0.55]} color="#955e48"/>
    <group position={[3.8, 4.4, -6]} rotation={[0, 0, Math.sin(frame / 20) * 0.055]}>
      <Box at={[0, -0.4, 0]} size={[0.09, 0.9, 0.09]} color="#5b3f3b"/>
      <Box at={[0, -0.9, 0]} size={[1.5, 0.32, 0.8]} color="#f1bc6c"/>
    </group>
  </>;
}

function Window({frame}) {
  return <>
    <Box at={[0, 0, -9]} size={[20, 12, 0.3]} color="#bcddd5"/>
    <Box at={[2.5, 2, -8.7]} size={[6, 4.8, 0.2]} color="#faf3d6"/>
    <Box at={[2.5, 2, -8.5]} size={[5.6, 4.4, 0.2]} color="#acddeb"/>
    <Box at={[2.5, 2, -8.35]} size={[0.16, 4.45, 0.2]} color="#fff2cf"/>
    <Box at={[2.5, 2, -8.35]} size={[5.6, 0.16, 0.2]} color="#fff2cf"/>
    <mesh position={[4.1, 3.1, -8.28]}><circleGeometry args={[0.65, 32]}/><meshBasicMaterial color="#ffe990"/></mesh>
    <Box at={[0, -2.9, -2]} size={[9, 0.4, 2.8]} color="#e3ac75"/>
    <group position={[-3.7, -2.3, -3]} rotation={[0, 0, Math.sin(frame / 24) * 0.08]}>
      <Box at={[0, 0.6, 0]} size={[0.21, 1.2, 0.2]} color="#488a62"/>
      <Box at={[-0.25, 1.1, 0]} size={[0.86, 0.3, 0.2]} color="#67b477"/>
      <Box at={[0, 0, 0]} size={[0.88, 0.6, 0.7]} color="#da9576"/>
    </group>
  </>;
}

function Pot({seed, water, growth, lean}) {
  return <svg width="525" height="590" viewBox="0 0 525 590"
    style={{position: 'absolute', left: 420, top: 670, overflow: 'visible'}}>
    <ellipse cx="260" cy="528" rx="172" ry="20" fill="#24172640"/>
    <path d="M99 322l42 170q9 35 49 35h140q31 0 42-35l45-170Z"
      fill="#e78b69" stroke={INK} strokeWidth="10"/>
    <ellipse cx="257" cy="322" rx="159" ry="51" fill={water ? '#614135' : '#906145'}
      stroke={INK} strokeWidth="10"/>
    {seed < 1 && <ellipse cx={190 + 65 * seed} cy={115 + 212 * seed}
      rx="17" ry="11" fill="#e9ad5d" stroke={INK} strokeWidth="5"/>}
    {water > 0 && water < 1 && [0, 1, 2].map((i) => <ellipse key={i}
      cx={211 + i * 43} cy={160 + ((water * 2 + i / 3) % 1) * 157}
      rx="8" ry="14" fill="#7cd7ed" stroke={INK} strokeWidth="4"/>)}
    <g transform={`translate(255 324) rotate(${lean * 22}) scale(${growth})`}>
      <path d="M0 0Q-26-72 0-169" fill="none" stroke="#397853" strokeWidth="18" strokeLinecap="round"/>
      <path d="M-6-93Q-95-86-126-151Q-47-174-6-93ZM-1-136Q38-212 110-179Q70-113-1-136Z"
        fill="#71be78" stroke={INK} strokeWidth="7" strokeLinejoin="round"/>
    </g>
  </svg>;
}

function Planting({frame, cue}) {
  const seed = reveal(frame, cue('seed'), 21);
  const water = reveal(frame, cue('water'), 17);
  return <>
    <Person x={110} y={895} frame={frame} gesture={seed}/>
    <Pot seed={seed} water={water} growth={0} lean={0}/>
  </>;
}

function Growing({frame, cue}) {
  const growth = reveal(frame, cue('sprout'), 27);
  const lean = reveal(frame, cue('lean'), 18);
  return <>
    <Person x={110} y={895} frame={frame} gesture={growth} accent="#2aa79b"/>
    <Pot seed={1} water={1} growth={growth} lean={lean}/>
  </>;
}

// First scene starts at frame 0. Each later scene starts at its named cue.
export const scenes = [
  {id: 'bench', World: Bench, Action: Planting,
    sky: '#f4d6b6', floor: '#e5c49f', light: '#ffd79f'},
  {id: 'window', start: 'morning', World: Window, Action: Growing,
    sky: '#b3d8dd', floor: '#dee7c9', light: '#fff1c6'},
];
