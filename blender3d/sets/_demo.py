"""Kit demo / smoke test: a farmhouse, two people, a car. Run with any 3-scene story + timing.json."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(); ground(); hills(); trees([(-14, 18, 1.4), (12, 22, 1.6), (25, 10, 1.3)])
house(0, 8)
sign("sign1", "FARM", (4.5, 2.5, 0))
bob = person("bob", SHIRT_BLUE, PANTS_DARK, hat="cap", hat_col=(0.15, 0.2, 0.35), moustache=True)
ann = person("ann", SHIRT_RED, PANTS_BROWN, hair=(0.35, 0.2, 0.1), bun=True, dress=True)
van = car("van", (0.2, 0.5, 0.7))
SHOTS = {"wide": ((0, -14, 4.5), (0, 4, 2.0), (0, -12.5, 4.2), (0, 4, 2.0)),
         "two":  ((0, -6.5, 2.7), (0, 0, 2.0), (0, -6.0, 2.65), (0, 0, 2.0)),
         "road": ((-2, -16, 3.0), (2, -4, 1.0), (3, -16, 3.0), (6, -4, 1.0))}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    if s["shot"] == "road":
        hide(bob, ann); move(van, S.f0, S.f1, (-6, -4, 0), (12, -4, 0))
    else:
        put_person(bob, (-1.3, 0), "-y", "wave" if i == 0 else "think")
        put_person(ann, (1.3, 0), "-y", "cheer" if i == 0 else "shock")
        hide(van)
finish(linear=("van", "bob", "ann"))
