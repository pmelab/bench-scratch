# scratch

A tiny package of small value helpers, used to test the workbench's workflows end to end.

## Language

**Helper**:
A small, standalone function in `scratch` that does one job on a plain value and has no side effects.
_Avoid_: utility, util

**Topic module**:
A module of `scratch` that holds the helpers for one kind of value (`numbers`, `text`, `lists`).
_Avoid_: utils module, misc module

**List helper**:
A helper in the `lists` topic module: it takes any iterable and returns a new list, and never changes its input.
_Avoid_: iterator helper, sequence helper
