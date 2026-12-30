// TEAM_DIR=<team> node cues.js   writes cues.json (sound effect times, music sections) for audio.py
const X=require('./lib.js'),S=require(X.DIR+'/scenes.js');require('fs').writeFileSync(X.DIR+'/cues.json',JSON.stringify({cues:S.cues,music:S.music,dur:S.dur}));console.log(S.cues.length,'cues,',S.dur.toFixed(1),'s')
