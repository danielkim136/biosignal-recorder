# Build 1: amplifier and test bench

One battery-powered channel in a shielded box, and a bench that measures it. The
circuit is in design. Schematics, layout and predictions will be added here
before any measurement.

**This board never connects to a person.** It is cabled to a computer.

## Two configurations

The same board takes two sets of socketed parts.

| | Muscle | Spikes |
|---|---|---|
| Band | 20 to 500 Hz | 300 Hz to 5 kHz |
| Gain | About 200 | About 1,000 |
| Largest input | 5 mV peak | 1 mV peak |

## Test plan

An audio interface generates and records the signals, controlled from Python.

| Test | Passes when |
|---|---|
| Interface calibration | Three levels agree with a true-rms meter within 1% |
| Interface noise alone, inputs shorted | Under 200 nV/√Hz at 1 kHz |
| Gain sweep, both sets | Within 0.5 dB of simulation |
| Gain from known resistor noise | Within 5% of the sweep |
| Noise, input shorted and with 10 kΩ and 100 kΩ sources | Each within 20% of prediction |
| Shared-signal rejection, matched leads | At least 75 dB at 40 Hz and 1,020 Hz |
| Shared-signal rejection, 50 kΩ mismatch | Within 3 dB of prediction, with the cable shield grounded and driven |
| Feedthrough from source to output | At least 120 dB down, or the path is explained |
| Recovery from a 300 mV step | Under 1.2 s for muscle, 40 ms for spikes |

Measuring the gain a second way, from the thermal noise of known resistors,
catches calibration mistakes that the sweep would hide.

## Results

| Quantity | Predicted | Measured | Explanation |
|---|---|---|---|
| | | | Pending |

## When it is finished

Noise is within 20% of prediction for all three sources. A larger gap also passes
if it is under a factor of two and its cause is demonstrated.

**Stop rule:** if noise is still more than twice the prediction after two rebuilds
and the cause is unknown, the approach changes.
