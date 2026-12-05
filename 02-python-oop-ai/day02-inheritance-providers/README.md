# Phase 2, Day 2: OOP Inheritance for Multi-Provider LLM Clients

## Objective
Eliminate duplicated code across local and cloud AI providers by creating a shared `BaseLLM` parent class and specialized `LocalVLLM` and `CloudLLM` child classes using `super()`.

## Key Concepts & Verification
- Implemented `BaseLLM` parent class to manage shared `name`, `total_tokens`, `record_usage()`, and `summary()` methods.
- Subclassed `LocalVLLM(BaseLLM)` and `CloudLLM(BaseLLM)` using `super().__init__(name)` to extend provider-specific configuration (`port` vs. `region`).
