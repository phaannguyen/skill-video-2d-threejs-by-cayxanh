import React from 'react';
import {AbsoluteFill, Audio, Composition, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import timeline from '../timeline.json';
import captions from '../captions.json';
import cues from '../cues.json';
import {scenes} from './story.jsx';
import {Stage} from './studio.jsx';

let previous = 0;
for (const [index, scene] of scenes.entries()) {
  if (index === 0 && !scene.start) continue;
  const frame = cues[scene.start]?.frame;
  if (index === 0 || !Number.isInteger(frame) || frame <= previous || frame >= timeline.durationInFrames) {
    throw new Error('Scene start cue missing or out of order: ' + scene.id);
  }
  previous = frame;
}
if (!scenes.length) throw new Error('At least one scene is required.');

function Main() {
  const frame = useCurrentFrame();
  const scene = scenes.findLast((entry) => !entry.start || frame >= cues[entry.start].frame);
  const start = scene.start ? cues[scene.start].frame : 0;
  const caption = captions.find((entry) => frame >= entry.from && frame < entry.to);
  const cue = (name) => {
    if (!cues[name]) throw new Error('Unknown cue: ' + name);
    return cues[name].frame;
  };
  return <AbsoluteFill style={{overflow: 'hidden', fontFamily: 'Segoe UI, Arial, sans-serif'}}>
    <Stage frame={frame} localFrame={frame - start} scene={scene} cue={cue} />
    {caption && <div style={{position: 'absolute', bottom: 210, left: 54, right: 54,
      textAlign: 'center', color: '#fff', fontSize: caption.text.length > 13 ? 64 : 84,
      fontWeight: 900, whiteSpace: 'nowrap', WebkitTextStroke: '5px #000',
      paintOrder: 'stroke fill', textShadow: '0 5px 5px #000a'}}>{caption.text}</div>}
    <Audio src={staticFile('voice.wav')} />
  </AbsoluteFill>;
}

registerRoot(() => <Composition id="Main" component={Main}
  width={1080} height={1920} fps={timeline.fps} durationInFrames={timeline.durationInFrames} />);
