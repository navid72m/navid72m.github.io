// A height field in oblique projection. Paint from back to front so each
// ridge occludes the mesh behind it. No continuous render loop.
(() => {
  const canvas = document.querySelector('.plot canvas');
  const ctx = canvas.getContext('2d');
  const scale = Number(canvas.dataset.scale) || 2;
  canvas.width = 800*scale;
  canvas.height = 600*scale;
  ctx.scale(scale, scale);
  const {sin,cos,exp} = Math;
  function project(x,z) {
    const peak = (cx,cz,width,depth) => exp(-(((x-cx)/width)**2 + ((z-cz)/depth)**2));
    const height = 224*peak(371,354,109,74) + 134*peak(154,410,117,82)
      + 139*peak(621,382,115,87) + 84*peak(318,505,106,51)
      + 62*peak(567,530,110,51) + 35*peak(451,437,255,102);
    const phase = x + 14*sin(z/26) + 8*sin(x/19+z/30);
    const ripple = 0.055*sin(phase/14+z/30) + 0.025*cos(phase/6-z/15) + 0.014*sin(x/3+z/4);
    return z + Math.max(0,300-z)*.33*cos(x/38) - height*(1+ripple) + 7*sin(x/54 + z/25) + 4*sin(z/17-x/31);
  }
  const ink = ctx.createLinearGradient(0,120,0,585);
  for (const [stop,color] of [[0,'#e5f2ff'],[.2,'#8abaff'],[.53,'#477fff'],[.8,'#3761cf'],[1,'#192853']]) ink.addColorStop(stop,color);
  let previous;
  for(let z=236;z<=615;z+=3) {
    const row = [];
    const line = new Path2D();
    for(let i=-30;i<=230;i++) {
      const x = i*4 + (400-z)*.38;
      const y = project(x,z);
      row.push([x,y]);
      line.lineTo(x,y);
    }
    const face = new Path2D(line);
    face.lineTo(920,680);
    face.lineTo(-120,680);
    ctx.globalAlpha = Math.min(1,(z-236)/95);
    ctx.fillStyle = '#0b1230';
    ctx.fill(face);
    ctx.strokeStyle = ink;
    ctx.globalAlpha = Math.min(1,(z-236)/65);
    ctx.lineWidth = 1;
    ctx.stroke(line);
    if(previous) {
      ctx.beginPath();
      row.forEach(([x,y],i) => {
        ctx.moveTo(...previous[i]);
        ctx.lineTo(x,y);
      });
      ctx.lineWidth = .48;
      ctx.stroke();
    }
    previous = row;
  }
})();
