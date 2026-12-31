import * as T from './three.module.min.js';

export function universe(canvas) {
  const renderer = new T.WebGLRenderer({canvas,antialias:true,alpha:false});
  const scene = new T.Scene();
  const camera = new T.OrthographicCamera(-1,1,1,-1,.1,40);
  camera.position.z=10;
  const system = new T.Group();
  scene.add(system);
  let seed=754;
  const random=()=> (seed=seed*16807%2147483647)/2147483647;
  const tau=2*Math.PI;
  const vertexShader=`
    varying vec2 st;
    varying vec3 N;
    void main(){
      st=uv; N=normalMatrix*normal;
      gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
    }`;
  function shader(source,uniforms={},extra={}) {
    return new T.ShaderMaterial({vertexShader,uniforms,
      fragmentShader:'varying vec2 st; varying vec3 N;\n'+source,...extra});
  }
  const noise=`
    float hash(vec2 p){
      vec3 p3=fract(vec3(p.xyx)*.1031);
      p3+=dot(p3,p3.yzx+33.33);
      return fract((p3.x+p3.y)*p3.z);
    }
    float noise(vec2 p) {
      vec2 i=floor(p),f=fract(p);
      f=f*f*(3.-2.*f);
      return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),
                 mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
    }
    float fbm(vec2 p){
      float h=0.,a=.5;
      for(int i=0;i<8;i++){
        h+=a*noise(p);p=mat2(1.62,1.23,-1.23,1.62)*p+27.;a*=.52;
      }
      return h;
    }`;
  // Compute the expensive fractal fields once, entirely on the GPU.
  function bake(source,width) {
    const target=new T.WebGLRenderTarget(width,width/2,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});
    const pass=new T.Mesh(new T.PlaneGeometry(2,2),shader(noise+source));
    renderer.setRenderTarget(target);
    renderer.render(pass,camera);
    renderer.setRenderTarget(null);
    pass.material.dispose();pass.geometry.dispose();
    return target.texture;
  }
  const res=innerWidth<800?1024:2048;
  const mist=bake(`
    void main(){
      vec2 p=st*vec2(5.,3.);
      p.y+=.35*sin(p.x*1.8)-.68*p.x;
      vec2 warp=vec2(fbm(p),fbm(p+53.));
      float n=fbm((p+warp)*2.7);
      float w=exp(-abs(st.y-.45-.6*(st.x-.65)+.29*(warp.x-.5))*6.);
      float f=pow(n,4.)*w*4.;
      vec3 color=mix(vec3(.05,.48,.72),vec3(1.,.37,.13),smoothstep(.43,.66,warp.y));
      gl_FragColor=vec4(vec3(.012,.026,.06)+color*f+vec3(.02,.06,.11)*warp.y,1.);
    }`,res);
  const surface=bake(`
    void main(){
      vec2 p=st*vec2(11.,6.);
      float h=fbm(p+fbm(p*2.));
      float cloud=fbm(2.*p+vec2(1.8,1.)*fbm(2.*p+2.));
      float city=step(.52,h)*exp(-24.*abs(h-.52))*pow(hash(floor(gl_FragCoord.xy)),6.);
      gl_FragColor=vec4(h,cloud,city,1.);
    }`,res);
  const sky=new T.Mesh(new T.PlaneGeometry(1,1),shader(`
    uniform sampler2D sky;
    void main(){gl_FragColor=vec4(texture2D(sky,st).rgb*(.22+.78*smoothstep(.18,.94,st.x)),1.);}
  `,{sky:{value:mist}}));
  sky.position.z=-8;scene.add(sky);
  const phase={value:0};
  const planet=new T.Mesh(new T.SphereGeometry(1,128,96),shader(`
    uniform sampler2D field;
    uniform float phase;
    void main(){
      vec3 n=normalize(N);
      float rim=1.-max(n.z,0.);
      float day=dot(n,normalize(vec3(-.86,.53,-.25)));
      vec3 d=texture2D(field,st).rgb;
      float land=smoothstep(.50,.53,d.r);
      vec3 deep=vec3(.008,.03,.075);
      vec3 water=vec3(.015,.24,.36)+vec3(.06,.22,.23)*smoothstep(.4,.51,d.r);
      vec3 rock=mix(vec3(.29,.2,.085),vec3(.05,.11,.14),smoothstep(.52,.68,d.r));
      vec3 base=mix(water,rock,land);
      base=mix(base,vec3(.91,.92,.9),smoothstep(.54,.78,d.g)*.92);
      vec3 gold=vec3(1.,.51,.16);
      vec3 col=mix(deep+base*.19+gold*d.b*3.,base*1.24,smoothstep(-.2,.66,day));
      col+=pow(rim,2.)*mix(vec3(.015,.32,.62),vec3(1.,.65,.34),smoothstep(-.4,.9,day));
      if(phase>1.5) col=vec3(.009,.013,.032)+pow(rim,5.)*gold*1.9;
      gl_FragColor=vec4(col,1.);
    }`,{field:{value:surface},phase}));
  planet.rotation.z=.21;system.add(planet);
  const add={transparent:true,depthWrite:false,blending:T.AdditiveBlending};
  const aura=new T.Mesh(new T.PlaneGeometry(5,5),shader(`
    uniform float phase;
    void main(){
      vec2 p=(st-.5)*5.;
      float r=length(p);
      float sun=dot(normalize(p),vec2(-.8,.6));
      float h=max(0.,r-1.);
      vec3 c=mix(vec3(.02,.34,.7),vec3(1.,.48,.13),smoothstep(-.35,.84,sun+phase*.32));
      float power=.55*exp(-11.*h)+.11*exp(-2.*h)+.78*exp(-85.*h);
      if(phase==1.)power=.24*exp(-1.6*r);
      gl_FragColor=vec4(c*power,1.);
    }`,{phase},add));
  aura.position.z=-1.3;system.add(aura);
  function glow(size,tint){
    const mesh=new T.Mesh(new T.PlaneGeometry(size,size),shader(`
      uniform vec3 tint;
      void main(){
        vec2 p=st-.5;
        float r=length(p);
        float beam=exp(-abs(p.y)*300.-abs(p.x)*10.);
        gl_FragColor=vec4(tint*(1.2*exp(-r*35.)+.28*exp(-r*8.)+beam+2.*exp(-r*130.)),1.);
      }`,{tint:{value:new T.Vector3(...tint)}},add));
    system.add(mesh);
    return mesh;
  }
  const sun=glow(4,[1,.56,.23]);
  sun.position.set(-.8,.6,1.1);
  const core=glow(2,[1,.65,.24]);
  const cage=new T.Group();
  system.add(cage);
  for(const [r,d] of [[.65,0],[.94,1],[1.02,0]]){
    const geo=new T.IcosahedronGeometry(r,d);
    cage.add(new T.LineSegments(new T.WireframeGeometry(geo),new T.LineBasicMaterial({color:d?0x60bfef:0xffdb85,transparent:true,opacity:d?.45:.88})));
    cage.add(new T.Points(geo,new T.PointsMaterial({size:3,color:0xffdf97})));
  }
  const orbits=new T.Group();
  system.add(orbits);
  const moons=[];
  for(let i=0;i<7;i++){
    const orbit=new T.Group();
    orbit.rotation.order='ZXY';
    orbit.rotation.z=[.34,.34,.34,.34,-.61,1.12,.34][i];
    orbit.rotation.x=[1.27,1.27,1.27,1.27,1.32,1.43,1.27][i];
    const radius=[1.2,1.35,1.48,1.78,1.32,1.24,2.04][i];
    const path=[];
    for(let j=0;j<360;j++)path.push(new T.Vector3(radius*Math.cos(j*tau/360),radius*Math.sin(j*tau/360),0));
    orbit.add(new T.LineLoop(new T.BufferGeometry().setFromPoints(path),new T.LineBasicMaterial({
      color:i===4?0x71daf6:0xffcf87,transparent:true,opacity:[.42,.95,.57,.68,.46,.28,.32][i]})));
    orbits.add(orbit);
    const dot=glow(i===3?.8:.43,i===4?[.2,.75,1]:[1,.7,.32]);
    moons.push({orbit,radius,dot,angle:[.6,2.45,4.05,5.15,1.4,2.7,1.1][i]});
  }
  function particles(count,disk){
    const xyz=[],rgb=[],sizes=[];
    for(let i=0;i<count;i++){
      const angle=tau*random();
      const r=1.08+Math.pow(random(),1.4)*.96;
      if(disk) xyz.push(Math.cos(angle)*r,Math.sin(angle)*r,(random()-.5)*.05);
      else xyz.push((random()-.5)*11,(random()-.5)*6,-3-random()*4);
      const s=random()**5;
      sizes.push(.7+3.6*s);
      const br=(disk?.16:.32)+s*.67;
      rgb.push(...(random()<(disk?.86:.4)?[br,.66*br,.34*br]:[.45*br,.78*br,br]));
    }
    const geo=new T.BufferGeometry();
    for(const [k,v,n] of [['position',xyz,3],['tint',rgb,3],['radius',sizes,1]])
      geo.setAttribute(k,new T.Float32BufferAttribute(v,n));
    return new T.Points(geo,new T.ShaderMaterial({...add,
      vertexShader:`attribute float radius; attribute vec3 tint; varying vec3 c;
        void main(){c=tint;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=radius;}`,
      fragmentShader:`varying vec3 c;void main(){float d=distance(gl_PointCoord,vec2(.5));gl_FragColor=vec4(c*(1.-smoothstep(.0,.5,d)),1.);}`
    }));
  }
  const stars=particles(3900,false),dust=particles(14600,true);
  scene.add(stars);orbits.children[0].add(dust);
  const disk=new T.Mesh(new T.RingGeometry(1.04,2.15,384),shader(`
    void main(){
      float r=length(st-.5)*4.3;
      float strength=exp(-abs(r-1.29)*4.)*(.23+.16*sin(170.*r)+.08*cos(94.*r));
      gl_FragColor=vec4(vec3(1.,.52,.19)*strength,1.);
    }`,{},{...add,side:T.DoubleSide}));
  orbits.children[0].add(disk);

  let time=0, last=0, frame=0, paused=false, visible=true, x=0,y=0;
  const aim=new T.Vector2();
  const mobile=matchMedia('(max-width:740px),(max-aspect-ratio:1/1)');
  function draw(){
    planet.visible=phase.value!==1;
    cage.visible=core.visible=!planet.visible;
    sun.visible=planet.visible;
    planet.rotation.y=-.92+Math.sin(time*.052)*.42+x*.07;
    cage.rotation.set(.5+time*.08,time*.17,.24);
    orbits.rotation.set(y*.13+.06*Math.sin(time*.25),x*.18,phase.value===2?-.57:.02*Math.cos(time*.21));
    disk.scale.setScalar(phase.value===2?1.18:1);
    dust.rotation.z=time*.04;
    orbits.updateMatrixWorld();
    for(const {orbit,radius,dot,angle} of moons){
      const a=angle+time*.19/radius;
      dot.position.set(radius*Math.cos(a),radius*Math.sin(a),0)
        .applyMatrix4(orbit.matrix).applyMatrix4(orbits.matrix);
    }
    stars.position.set(x*.12,y*.08,0);
    renderer.render(scene,camera);
  }
  function tick(ms){
    frame=0;
    if(paused||!visible||document.hidden)return;
    const dt=Math.min(.06,(ms-last)/1000);
    if(dt>=.022){
      last=ms;time+=dt;
      x+=(aim.x-x)*.07;y+=(aim.y-y)*.07;
      draw();
    }
    frame=requestAnimationFrame(tick);
  }
  function refresh(){
    draw();
    if(!frame)frame=requestAnimationFrame(tick);
  }
  function resize(){
    const w=canvas.clientWidth,h=canvas.clientHeight;
    const r=mobile.matches?Math.min(w*.30,h*.16):Math.min(w*.156,h*.303);
    const cx=mobile.matches?.5:.726,cy=mobile.matches?.697:.505;
    renderer.setPixelRatio(Math.min(1.65,devicePixelRatio,1900/w));
    renderer.setSize(w,h,false);
    camera.left=-cx*w/r;camera.right=(1-cx)*w/r;
    camera.bottom=-cy*h/r;camera.top=(1-cy)*h/r;
    camera.updateProjectionMatrix();
    sky.scale.set(w/r,h/r,1);
    sky.position.set((.5-cx)*w/r,(.5-cy)*h/r,-8);
    stars.scale.set(w/r/10,h/r/5.5,1);
    refresh();
  }
  canvas.parentElement.parentElement.addEventListener('pointermove',e=>{
    aim.set(e.clientX/innerWidth-.5,e.clientY/innerHeight-.5);
  });
  new ResizeObserver(resize).observe(canvas);
  new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;if(visible)refresh()}).observe(canvas);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)refresh()});
  resize();
  return (index,stop)=>{phase.value=index;paused=stop;refresh()};
}
