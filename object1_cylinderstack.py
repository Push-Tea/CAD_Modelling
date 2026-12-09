import cadquery as cq
a = cq.Workplane("XY").cylinder(24.257, 42.16)
b = cq.Workplane("XY").workplane(offset=19.1285).cylinder(14, 23.5)
c = cq.Workplane("XY").workplane(offset=27.1285).cylinder(2, 10)

from cadquery import vis
result=c.union(a.union(b))
vis.show(result)