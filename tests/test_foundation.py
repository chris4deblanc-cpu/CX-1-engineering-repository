from pathlib import Path
import hashlib
import sys
import yaml
import trimesh
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.inspect_benchmark import inspect
from tools.smoke_cad import smoke

def test_parameter_index():
    data=yaml.safe_load((ROOT/'parameters/aircraft.yaml').read_text()); records=data['records']
    assert data['aircraft']=='CX-1' and records
    assert len({r['id'] for r in records})==len(records)
    assert all(r['status']=='legacy_intent' and not r['verified'] for r in records)
    assert next(r for r in records if r['id']=='CX1-130-P01')['value']==508

def test_benchmark_unassigned():
    d=yaml.safe_load((ROOT/'benchmark/manifest.yaml').read_text()); assert d['sha256'] is None and d['source_units'] is None

def test_mesh_inventory(tmp_path):
    p=tmp_path/'test.stl'; trimesh.creation.box(extents=[20,30,10]).export(p); original=p.read_bytes()
    r=inspect(p); assert r['source_units'] is None and r['extents_raw']==[20,30,10]
    assert r['watertight_after_exact_weld'] and r['face_connected_components_after_exact_weld']==1
    assert p.read_bytes()==original and r['sha256']==hashlib.sha256(original).hexdigest()

def test_cad_roundtrip():
    assert 'passed' in smoke()
