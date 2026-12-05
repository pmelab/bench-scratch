# scratch

A small package of text and number helpers, used to test the workbench's workflows end to end.

## Language

**Helper**:
A public function of `scratch.text` or `scratch.numbers`.
_Avoid_: utility, util

**Statistics helper**:
A helper of `scratch.numbers` that summarises a collection of numbers in one value: `mean`, `median` or `mode`.
_Avoid_: aggregate, stat

**Number**:
For a statistics helper, an `int` or a finite `float`. A `bool`, a numeric string, NaN or an infinity is not a number.
_Avoid_: numeric value

**Empty input**:
A collection given to a statistics helper that holds no numbers.
