import FreeCAD as App

doc = App.ActiveDocument or App.newDocument("SphereDemo")

sphere = doc.addObject("Part::Sphere", "MySphere")

sphere.Radius = 15.0

sphere.Placement.Base = App.Vector(10.0, 0.0, 5.0)

doc.recompute()