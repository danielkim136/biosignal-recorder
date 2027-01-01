# Build 2: wireless recorder

A battery-powered, four-channel recorder with onboard storage and Bluetooth. This
is a specification. No schematic exists yet, and work starts after build 1 is
published.

## Why two front ends

One electrode pair feeds both the build 1 amplifier and an
[Intan RHD2216](https://intantech.com/pricing.html), a commercial front end for
neural recording. Measuring the same signal with both gives a direct comparison.

## Planned blocks

| Block | Part |
|---|---|
| Reference front end | Intan RHD2216, four of 16 channels |
| Own channel | Plug-in board based on build 1 |
| Processor and radio | nRF54L15 module |
| Storage | microSD, because a radio link can drop data |
| Supplies | Separate low-noise regulators for analog and digital |

## Finished when

| Requirement | Target |
|---|---|
| Noise, 20 to 850 Hz, all four channels | 3.2 µV rms or less, within 20% of prediction |
| Amplitude agreement between the two front ends | Within 2% |
| Mains rejection with mismatched leads | Within 3 dB of prediction |
| One-hour recording | No missing samples |
| Added noise with the radio on | Under 10% |

## Safety

All of these tests use resistor networks in place of a body. Wearing the recorder
is a separate, optional step with its own safety tests, and the design has not
been certified to any standard.
