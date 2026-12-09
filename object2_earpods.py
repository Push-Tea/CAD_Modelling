import cadquery as cq
from cadquery import vis
box = (cq.Workplane("XY").box(6, 8, 3).edges().fillet(0.9).translate((0, 24.21, 0)))
body = (cq.Workplane("XY").box(61.45, 48.42, 24.31).edges().fillet(8))
result=body.cut(box)

vis.show(result)

print("modelling complete")

"""
result2=cq.Workplane("XY").sphere(20)
vis.show(result2)
"""
