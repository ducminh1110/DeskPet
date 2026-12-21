import os,sys
try:
    import pygame
except ImportError:
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"vendor"))
    import pygame

W,H,Z,G=640,360,6,300
ids=(["idle-%d"%j for j in range(1,5)]+["face-front-%d"%j for j in range(1,4)]+["talk-%d"%j for j in range(1,5)]+["look-%d"%j for j in range(1,5)]+["sad-%d"%j for j in range(1,5)]+["walk-%d"%j for j in range(1,7)]+["fall-1","fall-2"]+["land-%d"%j for j in range(1,4)]+["jump-%d"%j for j in range(1,6)]+["held-1","held-2"]+["type-%d"%j for j in range(1,5)]+["tap-foot-%d"%j for j in range(1,5)])
todo=[("talk",2.6,0,"Hello! I'm Mochi!"),("idle",1.5,0,""),("walk",2.5,110,"Let's go!"),("idle",1.0,0,""),("walk",2.5,-110,""),("jump",1.3,0,"Wheee!"),("talk",2.4,0,"Nice to meet you!"),("tap-foot",3.0,0,"Waiting for you..."),("look",1.2,0,""),("sad",3.0,0,"Feed me, please?"),("face-front",2.4,0,"Thank you!"),("type",3.0,0,"")]
fps={"idle":5,"talk":8,"walk":10,"look":4,"sad":3,"face-front":4,"type":9,"tap-foot":8}

def main():
    rec=sys.argv[1] if len(sys.argv)>1 else None
    if rec:
        os.environ["SDL_VIDEODRIVER"]="dummy"
    pygame.init()
    win=pygame.display.set_mode((W,H))
    pygame.display.set_caption("Mochi")
    sheet=pygame.image.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets","mochi_sheet.png")).convert_alpha()
    pics={m:pygame.transform.scale(sheet.subsurface((j*32,0,32,32)),(32*Z,32*Z)) for j,m in enumerate(ids) if (j+1)*32<=sheet.get_width()}
    pen=pygame.font.Font(pygame.font.match_font("dejavusans,arial,liberationsans"),26)

    def get(kind,t,f,loop=True):
        ms=[m for m in pics if m.rsplit("-",1)[0]==kind]
        j=int(t*f)
        return ms[j%len(ms) if loop else min(j,len(ms)-1)]

    x,k,s,t,clk=W/2,0,0,0.0,pygame.time.Clock()
    while True:
        dt=1/30 if rec else clk.tick(60)/1000
        for e in pygame.event.get():
            if e.type==pygame.QUIT or (e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE):
                return
        act,dur,v,say=todo[s]
        up,fl=0,v<0
        if act=="jump":
            if t<0.12:
                pic="jump-1"
            elif t<0.86:
                p=(t-0.12)/0.74
                up=130*4*p*(1-p)
                pic="jump-2" if p<0.3 else ("jump-3" if p<0.6 else "jump-4")
            else:
                pic=get("land",t-0.86,9,loop=False)
        else:
            pic=get(act,t,fps[act])
        x=min(max(x+v*dt,100),W-100)
        win.fill((0,0,0))
        cat=pygame.transform.flip(pics[pic],fl,False)
        win.blit(cat,(x-16*Z,G-30*Z-up))
        if say:
            msg=pen.render(say,True,(255,255,255))
            win.blit(msg,msg.get_rect(center=(W//2,50)))
        pygame.display.flip()
        if rec:
            os.makedirs(rec,exist_ok=True)
            pygame.image.save(win,os.path.join(rec,"f_%05d.png"%k))
            k+=1
            if k>=30*27:
                return
        t+=dt
        if t>=dur:
            t,s=0.0,(s+1)%len(todo)

main()
