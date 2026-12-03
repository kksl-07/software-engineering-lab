# Feature Builder

## Objective

Build a reusable component that combines default insurance features with quote-specific values and calculates a risk score.

## Problem

The original implementation introduced shared mutable state across instances and consecutive calls, potentially contaminating data between requests.

## Solution

Apply defensive copying at two levels:

- `__init__()`: isolate the internal configuration from the caller.
- `build()`: create an independent dictionary for each request.

Quote-specific values override defaults, and the risk score is calculated without modifying the original inputs.

## Design Trade-offs

A stateful component preserves a configuration snapshot across multiple requests.

A stateless component would simplify state management but require the configuration to be provided with each call.

Shallow copying is sufficient because the dictionary contains immutable values.

## Complexity

- Constructor: O(n)
- Build time: O(n + m)
- Build space: O(n + m)

Where n is the number of default features and m is the number of quote-specific features.

## Tests

Verify risk score calculation, instance isolation, request isolation and protection against external configuration changes.