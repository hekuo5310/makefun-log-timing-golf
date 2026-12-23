# sum took=Nms
import os,re
i=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
n=sorted(f for f in os.listdir(i) if f.endswith(".in"))[0]
s=sum(map(int,re.findall(rb"took=(\d+)ms",open(os.path.join(i,n),"rb").read())))
os.makedirs(o,exist_ok=True);open(os.path.join(o,n[:-3]+".out"),"w").write(str(s)+"\n")
