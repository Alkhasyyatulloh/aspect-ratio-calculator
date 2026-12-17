import argparse, math
def simplify(w,h):
    g=math.gcd(w,h); return w//g,h//g
def scale(w,h,new_w=None,new_h=None):
    if new_w: return new_w, round(h*new_w/w)
    if new_h: return round(w*new_h/h), new_h
    return w,h
PRESETS={"shorts":(1080,1920),"youtube":(1920,1080),"square":(1080,1080),"portrait":(1080,1350)}
def main(argv=None):
    p=argparse.ArgumentParser(description="Aspect ratio calculator")
    p.add_argument("width",type=int); p.add_argument("height",type=int)
    p.add_argument("--scale-width",type=int); p.add_argument("--scale-height",type=int)
    a=p.parse_args(argv)
    rw,rh=simplify(a.width,a.height)
    print(f"{a.width}x{a.height} = {rw}:{rh} ({a.width/a.height:.3f})")
    if a.scale_width or a.scale_height:
        print("scaled:", "x".join(map(str,scale(a.width,a.height,a.scale_width,a.scale_height))))
    for name,(w,h) in PRESETS.items():
        if simplify(w,h)==(rw,rh): print("matches preset:",name,f"{w}x{h}")
    return 0
if __name__=="__main__": raise SystemExit(main())
