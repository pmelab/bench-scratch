# bench-scratch

A small package of number and text helpers. It exists to test the workbench's workflows end to end.

## Language

### Text

**Case helper**:
A text helper that turns text into words and joins them in one naming style: snake case, camel case, Pascal case or kebab case. All case helpers find the same words in the same text.
_Avoid_: Case converter, case transform

**Word** (of a case helper):
A run of letters, digits and underscores in the lower-cased text, after punctuation is dropped; whitespace and hyphens separate words. A change from lower to upper case does not start a new word.
_Avoid_: Token, segment

**Slug**:
Text made safe for a URL by `slugify`: lower-case, with each run of spaces and punctuation as one hyphen. A slug is not a case helper result; its words can differ from the words of a case helper.
_Avoid_: Kebab case (for a slug)
