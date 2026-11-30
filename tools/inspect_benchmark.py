"""Read-only STL inventory. No inferred scale, repair or aircraft alignment."""
import argparse, hashlib, json, pathlib
import numpy as np
import trimesh

def inspect(path):
    path = pathlib.Path(path)
    raw = path.read_bytes()
    mesh = trimesh.load_mesh(path, file_type='stl', process=False)
    # STL commonly repeats vertex coordinates per triangle. Weld exact duplicate coordinates on a separate mesh for topology diagnostics.
    verts, inverse = np.unique(mesh.vertices, axis=0, return_inverse=True)
    welded = trimesh.Trimesh(vertices=verts, faces=inverse.reshape(-1)[mesh.faces], process=False)
    if not len(mesh.faces) or not np.isfinite(mesh.vertices).all():
        raise ValueError('Empty mesh or nonfinite coordinates')
    return {'filename':path.name,'sha256':hashlib.sha256(raw).hexdigest(), 'bytes':len(raw),'source_units':None,'bounds_raw':mesh.bounds.tolist(),'extents_raw':mesh.extents.tolist(),'triangle_count':len(mesh.faces),'vertex_count_raw':len(mesh.vertices),'vertex_count_exact_weld':len(verts),'watertight_after_exact_weld':bool(welded.is_watertight),'winding_consistent_after_exact_weld':bool(welded.is_winding_consistent),'face_connected_components_after_exact_weld':len(welded.split(only_watertight=False)), 'limitations':'Raw coordinates, no confirmed units or datums; exact duplicate weld for topology only, no repair or source modification.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('stl',type=pathlib.Path); p.add_argument('--output',type=pathlib.Path); a=p.parse_args()
    report=json.dumps(inspect(a.stl),indent=2)
    if a.output:
        if a.output.resolve()==a.stl.resolve() or a.output.exists(): raise ValueError('Output must be a new file, distinct from benchmark')
        a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(report+'\n')
    print(report)
