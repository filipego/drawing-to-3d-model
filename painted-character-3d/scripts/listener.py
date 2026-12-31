# Stands in for the Godot editor, so an embedded game gets its window size. run.sh starts it.
import socket,struct,sys,threading,time
w,h,portfile=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
def u(*a): return struct.pack('<%di'%len(a),*a)
def text(t):
    b=t.encode(); return u(4,len(b))+b+b'\0'*(-len(b)%4)
def msg(name,args):
    body=u(28,3)+text(name)+u(2,1)+u(28,len(args))+b''.join(args); return u(len(body))+body
s=socket.socket(); s.bind(("127.0.0.1",0)); s.listen(1); s.settimeout(60)
open(portfile,"w").write(str(s.getsockname()[1]))
c,_=s.accept(); c.settimeout(None)
def push():
    for _ in range(8):
        try: c.sendall(msg("embed:window_size",[u(6,w,h)]))
        except OSError: return
        time.sleep(.25)
threading.Thread(target=push,daemon=True).start()
try:
    while c.recv(65536): pass
except OSError: pass
