import React, {useRef, useState} from 'react';
import {AbsoluteFill, interpolate, useDelayRender} from 'remotion';
import {Canvas, useFrame} from '@react-three/fiber';

export const INK = '#241726';
export const reveal = (frame, start, duration = 20) =>
  interpolate(frame, [start, start + duration], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: (x) => x * x * (3 - 2 * x),
  });

export function Box({at, size, color}) {
  return <mesh position={at}>
    <boxGeometry args={size}/><meshStandardMaterial color={color} roughness={0.9}/>
  </mesh>;
}

function Camera({frame, onFirstDraw}) {
  const ready = useRef(false);
  useFrame(({camera, gl, scene}) => {
    camera.position.set(Math.sin(frame / 75) * 1.05, 2.5, 13);
    camera.lookAt(0, 0, -2);
    gl.render(scene, camera);
    if (!ready.current) {
      ready.current = true;
      onFirstDraw();
    }
  }, 1);
  return null;
}

export function Person({x, y, frame, accent = '#e85d5d', gesture = 0}) {
  const blink = frame % 118 >= 113;
  return <svg viewBox="0 0 250 422" width="250" height="422"
    style={{position: 'absolute', left: x, top: y, overflow: 'visible'}}>
    <ellipse cx="122" cy="398" rx="83" ry="14" fill="#24172647"/>
    <path d="M96 274 84 326 63 386h-14 M149 274l14 52 22 60h14" fill="none"
      stroke={INK} strokeWidth="21" strokeLinecap="round" strokeLinejoin="round"/>
    <g transform={`translate(0 ${Math.sin(frame / 10) * 2})`}>
      <path d={`M80 175 48 209 37 251 M163 175 198 ${208 - gesture * 45} 231 ${244 - gesture * 105}`}
        fill="none" stroke={INK} strokeWidth="19" strokeLinecap="round" strokeLinejoin="round"/>
      <rect x="74" y="154" width="99" height="130" rx="22" fill={accent} stroke={INK} strokeWidth="8"/>
      <circle cx="123" cy="96" r="62" fill="#fff0d9" stroke={INK} strokeWidth="8"/>
      <path d="M65 83q10-55 60-52 45 1 59 52-54-20-119 0Z" fill="#523425"/>
      {[102, 144].map((cx) => <ellipse key={cx} cx={cx} cy="100" rx="5" ry={blink ? 1.5 : 6} fill={INK}/>)}
      <path d="M106 121q17 18 34 0" fill="none" stroke={INK} strokeWidth="5" strokeLinecap="round"/>
    </g>
  </svg>;
}

export function Stage({frame, localFrame, scene, cue}) {
  const {World, Action, sky, floor, light} = scene;
  const {delayRender, continueRender} = useDelayRender();
  const [firstDraw] = useState(() => delayRender('Waiting for the first Three.js frame'));
  return <AbsoluteFill style={{backgroundColor: sky}}>
    <Canvas orthographic dpr={1} camera={{position: [0, 2.5, 13], zoom: 80}}
      gl={{antialias: true, preserveDrawingBuffer: true}} style={{position: 'absolute', inset: 0}}>
      <Camera frame={frame} onFirstDraw={() => continueRender(firstDraw)}/>
      <color attach="background" args={[sky]}/>
      <ambientLight intensity={1.6}/>
      <directionalLight position={[2, 6, 5]} color={light} intensity={2}/>
      <Box at={[0, -4.2, -4]} size={[30, 0.3, 35]} color={floor}/>
      <World frame={frame} localFrame={localFrame} cue={cue}/>
    </Canvas>
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(transparent 65%, #24172620)'}}/>
    <Action frame={frame} localFrame={localFrame} cue={cue}/>
  </AbsoluteFill>;
}
