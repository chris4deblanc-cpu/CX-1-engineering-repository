"""Non-aircraft test coupon: geometry kernel and STEP round trip."""
import tempfile
from pathlib import Path
import cadquery as cq

def smoke():
    solid=cq.Workplane('XY').box(20,30,10).val()
    assert solid.isValid() and abs(solid.Volume()-6000)<1e-6
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'coupon.step'; cq.exporters.export(solid,str(p))
        restored=cq.importers.importStep(str(p)).val()
        assert restored.isValid() and abs(restored.Volume()-6000)<1e-6
    return 'Valid 20 x 30 x 10 mm coupon, 6000 cubic mm; STEP round trip passed.'
if __name__=='__main__': print(smoke())
