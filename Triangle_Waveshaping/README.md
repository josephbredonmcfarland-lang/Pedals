# Triangle Wave Shaper Fuzz Pedal

A guitar pedal that shapes the signal toward a triangle wave, for a fuzzy, analog-synth-style tone.

**Status:** in progress (schematic in KiCad)

## Sound goal

- Soft triangle-wave fuzz with character
- It is fine for the triangle shape to fall off with amplitude, as long as the tone does not go clean

## Signal chain

1. Input buffer
2. Diode clipping
3. Integrator
4. Inverting preamp
5. Output buffer / conditioning

## Hardware

| Item | Choice |
|---|---|
| Power | Single 9 V battery |
| Bias (Mid_Rail) | 100k / 100k divider, 4.5 V nominal |
| Op amp | TL074CN, through-hole quad (schematic previously used OPA4134) |

### Op amp sections

| Section | Function |
|---|---|
| U1A | Input buffer |
| U1B | Integrator |
| U1C | Inverting preamp |
| U1D | Output buffer |
| U1E | Power |

## Input signal

- Source: guitar with active pickups
- Maximum output: 1.64 Vrms at full volume (about 2.3 V peak, 4.6 V peak-to-peak for a sine wave)

## To do

- [ ] Update the schematic for the TL074CN
- [ ] Limit the signal at the buffer input
- [ ] Calculate component values
- [ ] Simulate the full circuit with every stage tapped
