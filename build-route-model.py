#!/usr/bin/env python3
"""Build reproducible offline geometry from exact Gaia DR1 benchmark inputs."""
from pathlib import Path
import argparse, collections, gzip, json, math, hashlib, struct
import numpy as np

N = 2_079_471
UNIT = 1_000_000
BASE_SCORE = 288_843_524
NAMES = "ABC"
EXPECTED = dict(A=2539, B=2363, C=2686)
INPUT_NAMES={n:f"gaia2079471.288843497.{n}.tour.txt" for n in NAMES}

def opener(path):
    return gzip.open(path, "rb") if str(path).endswith(".gz") else open(path,"rb")

def xyzread(path):
    xyz = np.empty((N,3),np.int64)
    with opener(path) as f:
        count=0
        for line in f:
            fields=line.split()
            assert len(fields)==3 and all(v[-7:-6]==b"." for v in fields)
            xyz[count]=[int(v.replace(b".", b"")) for v in fields]
            count+=1
    assert count==N
    return xyz

def edgeread(path):
    with opener(path) as f:
        tour=np.fromiter((int(v)-1 for v in f),np.int64)
    assert len(tour)==N and tour.min()==0 and tour.max()==N-1
    assert np.unique(tour).size==N
    after=np.roll(tour,-1)
    return np.sort(np.minimum(tour,after)*N+np.maximum(tour,after))

def score_edge(xyz, a, b):
    q=sum((int(u)-int(v))**2 for u,v in zip(xyz[a],xyz[b]))
    return (math.isqrt(4*q)+UNIT)//(2*UNIT)

def puv(keys):
    return np.column_stack((keys//N, keys%N))

def edgeparts(old, new, xyz):
    removed=puv(np.setdiff1d(old,new,assume_unique=True))
    added=puv(np.setdiff1d(new,old,assume_unique=True))
    assert len(removed)==len(added)
    p={}
    def find(x):
        if x not in p: p[x]=x
        while x!=p[x]:
            p[x]=p[p[x]]
            x=p[x]
        return x
    for a,b in np.concatenate((removed,added)):
        a,b=int(a),int(b)
        p[find(a)]=find(b)
    groups=collections.defaultdict(lambda:[[],[]])
    for k,es in enumerate((removed,added)):
        for a,b in es:
            a,b=int(a),int(b)
            groups[find(a)][k].append([a,b,score_edge(xyz,a,b)])
    for x in groups.values():
        assert len(x[0])==len(x[1])
        assert collections.Counter(v for a,b,w in x[0] for v in (a,b))==collections.Counter(v for a,b,w in x[1] for v in (a,b))
    parts=sorted(groups.values(),key=lambda x:(sum(e[2] for e in x[1])-sum(e[2] for e in x[0]), -len(x[0]),x[0][0]))
    return parts

def filehash(path):
    with open(path,"rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def assemble(args):
    xyz=xyzread(args.coordinates)
    old=edgeread(args.baseline)
    assert len(old)==N and np.all(old[1:]>old[:-1])
    if args.verify_baseline:
        assert sum(score_edge(xyz,int(a),int(b)) for a,b in puv(old))==BASE_SCORE
    routes={}
    allids=set()
    for name in NAMES:
        new=edgeread(args.tours/INPUT_NAMES[name])
        assert np.all(new[1:]>new[:-1])
        parts=edgeparts(old,new,xyz)
        assert sum(len(x[0]) for x in parts)==EXPECTED[name]
        comps=[]
        for i,(r,a) in enumerate(parts,1):
            points=sorted({v for u,vv,w in r for v in (u,vv)})
            allids.update(points)
            delta=sum(x[2] for x in a)-sum(x[2] for x in r)
            comps.append({"i":i,"w":delta,"n":len(r),"p":points,"r":r,"a":a})
        assert sum(c["w"] for c in comps)==-27
        routes[name]={"components":comps,"replacements":EXPECTED[name],"sha256":filehash(args.tours/INPUT_NAMES[name]),"gains":sum(c["w"] for c in comps if c["w"]<0),"losses":sum(c["w"] for c in comps if c["w"]>0)}
    # Context is a reproducible 1:290 sample of Waterloo's edges unchanged in all A/B/C.
    # A second stream holds all globally common two-hop edges around the changed vertices.
    common=old.copy()
    for name in NAMES:
        changed=np.fromiter((u*N+v for c in routes[name]["components"] for u,v,_ in c["r"]),np.int64)
        common=np.setdiff1d(common,changed,assume_unique=True)
    assert len(common)<len(old)
    ci=puv(common)
    sample=ci[::290].tolist()
    local=ci[np.isin(ci,list(allids)).any(axis=1)].tolist()
    # Level 2 local context also useful for zooms, but only edge-adjacent to local targets.
    local_ids={v for e in local for v in e}
    local=ci[np.isin(ci,list(local_ids|allids)).any(axis=1)].tolist()
    allids.update(v for e in [*sample,*local] for v in e)
    ids=sorted(allids)
    index={v:i for i,v in enumerate(ids)}
    for route in routes.values():
        for c in route["components"]:
            c["p"]=[index[v] for v in c["p"]]
            for layer in ("r","a"):
                c[layer]=[[index[u],index[v],w] for u,v,w in c[layer]]
    data={"v":N,"base":BASE_SCORE,"routes":routes,"points":[[v+1,*[int(x) for x in xyz[v]]] for v in ids],"sample":[[index[v] for v in e] for e in sample],"local":[[index[v] for v in e] for e in local], "inputs":{"coordinates_sha256":filehash(args.coordinates),"baseline_sha256":filehash(args.baseline)}}
    return data

def mesh_cylinder(segments, radius):
    positions, normals, indices = [], [], []
    radial_count=8
    for a,b in segments:
        v=b-a
        length=np.linalg.norm(v)
        if length==0:continue
        v/=length
        axis=np.zeros(3)
        axis[int(np.argmin(np.abs(v)))]=1
        e0=np.cross(v,axis);e0/=np.linalg.norm(e0)
        e1=np.cross(v,e0)
        k=len(positions)
        pts=[]
        for j in range(radial_count):
            t=2*math.pi*j/radial_count
            pts.append(e0*math.cos(t)+e1*math.sin(t))
        for end in (a,b):
            for d in pts:
                positions.append(end+radius*d)
                normals.append(d)
        for j in range(radial_count):
            m=(j+1)%radial_count
            indices.extend((k+j,k+m,k+radial_count+m,k+j,k+radial_count+m,k+radial_count+j))
        for end, direction in ((a,-1),(b,1)):
            start=len(positions)
            positions.append(end)
            normals.append(direction*v)
            for d in pts:
                positions.append(end+radius*d)
                normals.append(direction*v)
            for j in range(radial_count):
                xy=(start+1+j,start+1+(j+1)%radial_count)
                indices.extend((start,*(xy if direction==1 else xy[::-1])))
    return positions,normals,indices

def mesh_stars(pts,radius):
    positions,normals,indices=[],[],[]
    for p in pts:
        for a in (-1,1):
            for b in (-1,1):
                for c in (-1,1):
                    v=[np.array(x) for x in [(a,0,0),(0,b,0),(0,0,c)]]
                    if a*b*c==-1:v[1],v[2]=v[2],v[1]
                    normal=(v[0]+v[1]+v[2])/math.sqrt(3)
                    indices.extend(range(len(positions),len(positions)+3))
                    positions.extend(p+radius*x for x in v)
                    normals.extend([normal]*3)
    return positions,normals,indices

def glb(data, cid, path):
    c=data["routes"]["A"]["components"][cid-1]
    assert all(data["routes"][k]["components"][cid-1]==c for k in "BC")
    p={i:np.asarray(data["points"][i][1:],dtype=np.float64) for i in c["p"]}
    origin=np.mean(list(p.values()),axis=0)
    for i,x in p.items():
        x=(x-origin)/1e7
        p[i]=x[[0,2,1]] * np.array([1,1,-1]) # proper rotation; glTF y-up
    span=max(np.ptp(list(p.values()),axis=0))
    layers=[("Waterloo only - removed", [1,.38,.1,1],mesh_cylinder([(p[a],p[b]) for a,b,_ in c["r"]],span*(.005 if cid==2 else .0016))),
            ("Alternatives A B C - added", [.07,1,.73,1],mesh_cylinder([(p[a],p[b]) for a,b,_ in c["a"]],span*(.0037 if cid==2 else .0012))),
            ("Unmoved benchmark vertices", [.85,.91,1,1],mesh_stars(p.values(),span*(.013 if cid==2 else .0038)))]
    d={"asset":{"version":"2.0","generator":"Gaia route-model generator"},"scene":0,"scenes":[{"name":f"Gaia DR1 · group {cid}","nodes":list(range(len(layers)))}],
       "nodes":[],"meshes":[],"materials":[],"bufferViews":[],"accessors":[],
       "extras":{"benchmark":"University of Waterloo gaia2079471","group":cid,"netParsecs":c["w"]/10,"removedRoundedParsecs":sum(x[2] for x in c["r"])/10,"addedRoundedParsecs":sum(x[2] for x in c["a"])/10,"sceneUnit":"1 parsec (not 1 metre)","sceneAxes":"X, Z, −Y relative to origin; vertex marker and tube widths illustrative","xyzOriginParsecs":(origin/1e7).tolist(),"allThreeAlternatives":True,"vertexIDs":[data["points"][i][0] for i in c["p"]]}}
    buf=bytearray()
    def add(data, dtype, typ, target, component):
        values=np.array(data,dtype=dtype)
        by=values.tobytes()
        assert len(buf)%4==0
        vi=len(d["bufferViews"])
        d["bufferViews"].append({"buffer":0,"byteOffset":len(buf),"byteLength":len(by),"target":target})
        buf.extend(by)
        while len(buf)%4:buf.append(0)
        ai=len(d["accessors"])
        e={"bufferView":vi,"byteOffset":0,"componentType":component,"count":len(values),"type":typ}
        if typ=="VEC3" and target==34962:
            e["min"]=values.min(axis=0).tolist();e["max"]=values.max(axis=0).tolist()
        d["accessors"].append(e)
        return ai
    for i,(name,color,(positions,normals,indices)) in enumerate(layers):
        a=add(positions,"<f4","VEC3",34962,5126)
        b=add(normals,"<f4","VEC3",34962,5126)
        e=add(indices,"<u4","SCALAR",34963,5125)
        d["nodes"].append({"name":name,"mesh":i})
        d["meshes"].append({"name":name,"primitives":[{"attributes":{"POSITION":a,"NORMAL":b},"indices":e,"material":i,"mode":4}]})
        d["materials"].append({"name":name,"pbrMetallicRoughness":{"baseColorFactor":color,"metallicFactor":0,"roughnessFactor":.7},"emissiveFactor":[x*.15 for x in color[:3]]})
    d["buffers"]=[{"byteLength":len(buf)}]
    j=json.dumps(d,ensure_ascii=False,separators=(",",":")).encode()
    j+=b" "*(-len(j)%4)
    binary=struct.pack("<4sII",b"glTF",2,28+len(j)+len(buf))+struct.pack("<I4s",len(j),b"JSON")+j+struct.pack("<I4s",len(buf),b"BIN\0")+buf
    path.write_bytes(binary)



def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("coordinates",type=Path)
    p.add_argument("baseline",type=Path)
    p.add_argument("tours",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--verify-baseline",action="store_true",help="also recompute exact score of the full Waterloo tour")
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    data=assemble(args)
    for name,route in data["routes"].items():
        cs=route["components"]
        print(name, "components",len(cs),"neg/zero/pos",sum(c["w"]<0 for c in cs),sum(c["w"]==0 for c in cs),sum(c["w"]>0 for c in cs),"save/add tenths",route["gains"],route["losses"],"top (id,net tenths,edges)",[(c["i"],c["w"],c["n"]) for c in cs[:10]])
    write_models(data,args.out)

def write_models(data,out):
    packed=json.dumps(data,separators=(",",":"))
    (out/"route-changes.json").write_text(packed+"\n")
    template=Path(__file__).with_name("route-model-template.html").read_text()
    assert template.count("__GAIA_MODEL_DATA__")==1
    (out/"gaia-route-3d.html").write_text(template.replace("__GAIA_MODEL_DATA__",packed))
    glb(data,1,out/"gaia-route-largest-saving.glb")
    glb(data,2,out/"gaia-route-A-detail.glb")

if __name__=="__main__": main()
