---
type: index
tags: [index]
---

# Courses index

One folder per course (for example `Courses/Statistics 101/`). Use `Templates/course-lecture.md` for each lecture, and link every new term to a note in `Concepts/`.

```dataview
TABLE course, lecture, date
FROM "Courses"
WHERE type = "lecture"
SORT course ASC, lecture ASC
```
