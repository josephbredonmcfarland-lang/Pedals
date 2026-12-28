import numpy as np
# Supply Voltage and midrail
Vs = 9
Vmid = 4.5
# Guitar input readings
Vrms = 1.64
Vp = np.sqrt(2)*Vrms
# input stage calculations and equations
C = 10*10**(-9)
R1 = 680e3
R2 = 330e3
Zin = R1 + R2
k = R2/Zin
fc = 1/(2*np.pi*Zin*C)

def H(w):
    Z1 = R1 + 1/(1j*w*C)
    return R2 / (R2+Z1)
# Diode protection
V_led = 1.5
# Simulation Values (Input)
f = 82.41
w = 2*np.pi*f
t = np.linspace(0, 3/f, 1000)
h = H(w)
Vplus = Vmid + Vp*np.abs(h)*np.cos(w*t + np.angle(h))

print(f"Vin peak:     {Vp:.3f} V")
print(f"K:            {k:.3f}")
print(f"Cutoff:       {fc:.1f} Hz")
print(f"Pin 3 peak:   {Vp * np.abs(h):.3f} V at {f} Hz")
print(f"Phase:        {np.degrees(np.angle(h)):.1f} deg")
print(f"Pin 3 range:  {Vplus.min():.2f} V to {Vplus.max():.2f} V")
print(f"LED margin:   {V_led - Vp*np.abs(h):.2f} V")
print(f"Jack peak to clamp: {V_led/k:.2f} V")

# Adjustable Diode Clipper

# Power switch LED OP-AMP supply and mid-rail
# LED Resistor
Idiode = 20e-3
R7 = (Vs-2)/Idiode
# Voltage Divider
R8 = 100e3
R9 = 100e3

print(f"RLED = {R7:.3f} Ohms")
