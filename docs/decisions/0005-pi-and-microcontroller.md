# 0005: Raspberry Pi for songs, Teensy for keys

**Status:** accepted for the Pi; the Teensy 4.1 is the working choice

## Context

A performance must not need a PC, and songs should arrive over Wi-Fi. A Raspberry
Pi Zero 2 is already on hand.

## Decision

- **Raspberry Pi Zero 2 W:** song library, web page, playlists, file checks, Wi-Fi.
- **Teensy 4.1:** strike timing, key control and safety limits.

The single-key rig uses only the Teensy.

## Why not the Pi alone?

Operating system pauses are not the main reason. They are usually short, and small
note-timing errors are hard to hear. The stronger reasons are that the Pi has no
analog inputs for sensors, has too few precise power-control outputs for 12 keys,
and needs an independent device to release the keys if it crashes.

## Alternatives

| Option | Outcome |
| --- | --- |
| Pi alone | Possible without sensors; needs extra driver chips and a separate cutoff |
| ESP32 alone | Wi-Fi and key control would compete on one chip |
| ESP32 + Teensy | Workable; more effort for the web page and file checks |
| Pi + Raspberry Pi Pico 2 | Cheaper; reconsider for 88 keys, which need several controllers |
| Arduino Uno | Too little memory and speed for 12 keys with feedback |
