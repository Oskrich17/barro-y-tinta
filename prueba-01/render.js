// node render.js frames t1,t2,... salida.jpg | node render.js seg ini fin salida.mp4
const{chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs');const[,,m,a,b,c]=process.argv,FPS=30;
(async()=>{const br=await chromium.launch(),p=await br.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/escena.html');await p.evaluate(()=>window.ready);
const f=t=>p.evaluate(t=>{render(t);return cv.toDataURL('image/jpeg',.93).split(',')[1]},t).then(x=>Buffer.from(x,'base64'));
if(m=='frames'){for(const t of a.split(','))fs.writeFileSync(`${b}_${t.padStart(5,'0')}.jpg`,await f(+t))}
else{const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',c],{stdio:['pipe',1,2]});for(let i=+a;i<+b;i++)if(!ff.stdin.write(await f(i/FPS)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise(r=>ff.on('close',r))}await br.close()})()
