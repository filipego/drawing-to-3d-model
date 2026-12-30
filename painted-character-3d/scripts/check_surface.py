"""Compare local-space triangle surfaces in two uncompressed, named GLB 2.0 meshes."""
import argparse
import json
import struct
from pathlib import Path
import numpy as np


def surfaces(path):
    data = path.read_bytes()
    magic, version, length, size, tag = struct.unpack_from("<4sIII4s", data)
    if (magic, version, length, tag) != (b"glTF", 2, len(data), b"JSON"):
        raise ValueError("Expected GLB 2.0 with JSON first")
    doc = json.loads(data[20:20+size])
    start = 28 + size
    if data[start-4:start] != b"BIN\0":
        raise ValueError("Missing embedded buffer")

    def read(index, kind):
        a = doc["accessors"][index]
        if "sparse" in a or a["type"] != kind or "bufferView" not in a:
            raise ValueError("Unsupported sparse or packed accessor")
        v = doc["bufferViews"][a["bufferView"]]
        if v["buffer"] != 0 or v.get("extensions"):
            raise ValueError("Expected a single uncompressed buffer")
        cols = 3 if kind == "VEC3" else 1
        types = {5126:"<f4"} if cols == 3 else {5121:"u1",5123:"<u2",5125:"<u4"}
        dt = np.dtype(types[a["componentType"]])
        offset = start + v.get("byteOffset",0) + a.get("byteOffset",0)
        return np.ndarray((a["count"],cols),dt,data,offset,
                          (v.get("byteStride",cols*dt.itemsize),dt.itemsize))

    result = {}
    for mesh in doc["meshes"]:
        name = mesh.get("name")
        if not name or name in result:
            raise ValueError("Meshes need unique names")
        parts = []
        for prim in mesh["primitives"]:
            if prim.get("mode",4) != 4 or "KHR_draco_mesh_compression" in prim.get("extensions",{}):
                raise ValueError("Only uncompressed triangle lists are supported")
            points = read(prim["attributes"]["POSITION"],"VEC3")
            ids = read(prim["indices"],"SCALAR").ravel() if "indices" in prim else np.arange(len(points))
            if not len(ids) or not np.isfinite(points).all() or ids.max() >= len(points):
                raise ValueError("Invalid triangle data")
            parts.append(points[ids].reshape(-1,3,3))
        result[name] = np.concatenate(parts)
    if not result:
        raise ValueError("Empty mesh set")
    return result


def canonical(triangles):
    # Sort exact coordinate triples, then triangles, ignoring vertex numbering and winding.
    packed = np.ascontiguousarray(triangles,dtype="<f4").copy()
    packed[packed == 0] = 0
    triples = packed.view("V12").reshape(-1,3)
    triples.sort(axis=1)
    return np.sort(triples.view("V36").ravel())


def compare(first, second):
    common = first.keys() & second.keys()
    changed = sorted(k for k in common if not np.array_equal(canonical(first[k]),canonical(second[k])))
    return dict(unchanged=len(common)-len(changed), changed=changed,
                added=sorted(second.keys()-first.keys()), missing=sorted(first.keys()-second.keys()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    args = parser.parse_args()
    report = compare(surfaces(args.before),surfaces(args.after))
    print(json.dumps(report,indent=2))
    raise SystemExit(int(any(report[k] for k in ("changed","added","missing"))))
