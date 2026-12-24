from __future__ import annotations

import math
def solve(a_m,eccentricity,inclination_rad,mu=3.986004418e14,j2=1.08262668e-3,radius_m=6378137):
    if min(a_m,mu,radius_m)<=0 or not 0<=eccentricity<1: raise ValueError("invalid orbit")
    n=math.sqrt(mu/a_m**3); return -1.5*j2*n*(radius_m/a_m)**2*math.cos(inclination_rad)/(1-eccentricity**2)**2
