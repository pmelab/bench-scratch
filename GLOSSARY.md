# scratch

A tiny text and number utility package, used to test the workbench's workflows end to end.

## Language

### Padding

**Width**:
The length a padded string must reach, counted in characters (code points), not in display columns.
_Avoid_: Length, size, columns

**Fill**:
The one character that padding adds to reach the width.
_Avoid_: Pad character, filler, padding string

**Pad left**:
Add fill before the text, so the text ends up right-aligned.
_Avoid_: Right-justify, align right

**Pad right**:
Add fill after the text, so the text ends up left-aligned.
_Avoid_: Left-justify, align left

**Center**:
Add fill on both sides of the text; when the fill does not split evenly, the extra character goes on the right.
_Avoid_: Pad center, align center
