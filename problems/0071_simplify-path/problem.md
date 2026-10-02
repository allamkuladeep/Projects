# 71. Simplify Path

**Medium** · Stack & Queue → *Stack (matching / simulation)*

Convert an absolute Unix path to its canonical form: single slashes, no trailing slash (except root), `.` removed, `..` goes up one level (not above root).

**Example**
```
"/home/" -> "/home"
"/../" -> "/"
"/home//foo/" -> "/home/foo"
"/a/./b/../../c/" -> "/c"
```
