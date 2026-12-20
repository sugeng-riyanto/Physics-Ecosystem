import React from 'react';
import {AbsoluteFill, Composition, OffthreadVideo, registerRoot, staticFile, useCurrentFrame, interpolate} from 'remotion';
const Demo:React.FC=()=>{
 const f=useCurrentFrame(), t=f/20;
 const peak=t>=4.1&&t<6.25, landed=t>=9.35;
 const badge=landed?'03  /  FIRST CONTACT':peak?'02  /  AT THE HIGHEST POINT':'01  /  THE KICK';
 const title=landed?'About 22.9 m downfield':peak?'The ball is still moving forward.':'What path will the ball follow?';
 const info=landed?'Flight time ≈ 2.16 s  •  Air resistance ignored':peak?'vᵧ = 0 at this instant. Gravity still points down.':'Initial speed 15 m s⁻¹  •  Launch angle 45°';
 const a=interpolate(f,[0,9],[0,1],{extrapolateRight:'clamp'});
 return <AbsoluteFill style={{fontFamily:'Arial, sans-serif',background:'#071d18',color:'white'}}>
  <OffthreadVideo src={staticFile('field.mp4')}/>
  <AbsoluteFill style={{background:'linear-gradient(180deg,rgba(5,19,19,.66) 0%,transparent 27%,transparent 70%,rgba(5,19,19,.86) 100%)'}}/>
  <div style={{position:'absolute',top:31,left:38,fontSize:15,fontWeight:800,letterSpacing:2.1,color:'#a0ffe3'}}>PHYSICS ECOSYSTEM</div>
  <div style={{position:'absolute',top:30,right:37,fontSize:13,fontWeight:700,letterSpacing:1.3}}>3D SIMULATION  ·  SLOW MOTION</div>
  <div style={{position:'absolute',left:40,bottom:34,opacity:a}}>
   <div style={{fontSize:13,fontWeight:800,letterSpacing:1.6,color:'#a0ffe3'}}>{badge}</div>
   <div style={{fontWeight:800,fontSize:38,margin:'5px 0 5px'}}>{title}</div>
   <div style={{fontSize:19,color:'#f0fbf7'}}>{info}</div>
  </div>
 </AbsoluteFill>;
};
const Root:React.FC=()=> <Composition id="FootballParabola" component={Demo} durationInFrames={220} fps={20} width={960} height={540}/>;
registerRoot(Root);
