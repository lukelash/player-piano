# 0002: Select the actuator by measurement

**Status:** proposed

## Context

Published sources describe how solenoid and voice-coil systems work, but we found
no comparable figures for noise, repeatability or cost per key. Those are the
project's main criteria.

## Decision

Build a single-key rig and compare candidates under
[TP-001](../test-plans/TP-001-single-key-actuator.md) before buying parts for 12
or 88 keys. A closed-loop, damped solenoid is the leading candidate.

## Consequences

This adds a milestone, but limits the cost of a wrong choice to a few parts.
