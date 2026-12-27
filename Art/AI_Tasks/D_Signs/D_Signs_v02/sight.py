import subprocess
shots=[('West','02/Route/Doors',205,80,90,25,0),('North','02/Route/Turn',167,79,102,31,2),('Fork','06/Views/Turn_Day',155,79,190,34,0),('End','06/Views/East_Day',801-500,109,29,6,0)]
svg='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 1260" width="2000" height="2520"><rect width="1000" height="1260" fill="#163B40"/><g fill="white" font-family="Noto Sans CJK SC" font-size="21"><text x="24" y="38">原机位　/　153 cm</text><text x="524" y="38">D  v02　/　挂位示意</text></g>'
for i,(n,p,x,y,w,h,r) in enumerate(shots):
 svg+=f'<g transform="translate(0 {60+i*300})">'
 for a in [0,500]:svg+=f'<image x="{a}" width="500" height="300" preserveAspectRatio="none" xlink:href="../../../../Park_{p}.jpg"/>'
 svg+=f'<image transform="translate({500+x+w/2} {y+h/2}) rotate({r})" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" preserveAspectRatio="none" xlink:href="{n}_Bilingual.png"/></g>'
open('Proof/Sight.svg','w').write(svg+'</svg>')
subprocess.run(['inkscape','Proof/Sight.svg','-o','Proof/Sight.png'],check=True)
