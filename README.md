# Biosignal Recorder

[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
![Status: design stage](https://img.shields.io/badge/status-design%20stage-orange)

A low-noise recorder for neural and muscle signals, designed from the first
amplifier up. Each specification is predicted first, then measured.

Neural signals are often under 100 µV at the electrode, on top of a steady
voltage thousands of times larger. The first amplifier has to reject that offset
and add almost no noise, because nothing later in the chain can recover what it
loses.

![Synthetic example: 100 microvolt spikes are invisible on a 300 millivolt electrode offset until the offset is removed](figures/problem.png)

*Synthetic data, drawn by [`examples/problem.py`](examples/problem.py).*

## Status

**Nothing has been built or measured yet.**

| Build | Scope | State |
|---|---|---|
| [1. Amplifier and test bench](docs/build-1.md) | One low-noise channel, and a bench that measures it automatically | In design |
| [2. Wireless recorder](docs/build-2.md) | Four channels, with that amplifier beside a commercial neural chip | Specified |
| 3. One extension | A custom chip, FPGA processing or wireless power | Chosen after build 2 |

## Approach

1. **Predict.** Calculate noise, gain and rejection by hand, then simulate.
2. **Publish the prediction** before the measurement.
3. **Measure** on a bench that was calibrated first.
4. **Explain the gap.** A miss counts as finished only when its cause is found.

## Build 1 targets

| Quantity | Target |
|---|---|
| Input noise, 300 Hz to 5 kHz, input shorted | Under 1 µV rms |
| Electrode offset tolerated | 300 mV |
| Gain | About 200 for muscle signals, 1,000 for spikes |
| Rejection of shared signals | At least 75 dB with matched leads |
| Agreement between predicted and measured noise | Within 20% for three source resistances |

The full list of tests is in [docs/build-1.md](docs/build-1.md).

## Prior work

Open wireless recorders and low-noise biosignal amplifiers already exist. The aim
here is a fully documented one, where every difference between prediction and
measurement is published, and a fair comparison with a commercial front end on
the same signal.

## Safety

Build 1 connects to a computer and must never touch a person. Build 2 is complete
without touching one either. This is not a medical device.

## Related projects

- [NeuroChain](https://github.com/danielkim136/neurochain): a simulation of a
  brain implant's sensing chain. It found that the result depends mostly on the
  first amplifier.
- [Referee](https://github.com/danielkim136/referee): a paused design for testing
  how recorders recover after stimulation.

## Licence

[MIT](LICENSE)
