# Mutability and Side Effects

## Objective

Implement a function that adds a claim to a list without modifying the original input.

## Solution

Use `None` as the default argument to avoid shared mutable state and create a shallow copy before modifying the list.

A shallow copy is sufficient because the list contains immutable integers. A deep copy would introduce unnecessary overhead.

## Key Concepts

- Object references and identity (`is` vs `==`)
- Mutable and immutable objects
- Shallow copy vs deep copy
- Mutable default arguments
- Side-effect prevention

## Complexity

- Time: O(n)
- Space: O(n)

The additional memory cost ensures that the original input remains unchanged.

## Tests

Verify input preservation, output correctness and independence between function calls.