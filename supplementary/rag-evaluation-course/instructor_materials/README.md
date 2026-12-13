# Instructor Materials

Resources for delivering the course. Slide decks live with their modules
(`course/<module>/slides.md`). Everything below can be printed or exported to Markdown.

| File | What it is | Command |
|---|---|---|
| `instructor_guide.py` | Per-module timing, common student questions, demo troubleshooting, teaching strategies | `python -m instructor_materials.instructor_guide` |
| `case_studies.py` | Four domain case studies: finance, healthcare, legal, e-commerce | `python -m instructor_materials.case_studies` |
| `optimization_examples.py` | Before/after examples: prompts, chunking, embedding choice, metric customization | `python -m instructor_materials.optimization_examples` |
| `INSTRUCTOR_DRY_RUN_CHECKLIST.md` | Checklist for a full dry run before delivery | Read it |

## Preparing to teach

1. Read the [dry-run checklist](INSTRUCTOR_DRY_RUN_CHECKLIST.md).
2. Run every module's notebooks once (see each module's README); several contain
   intentional bugs for students to fix, so know where they are.
3. Build and validate the course structure:
   ```bash
   python scripts/build_course_structure.py
   python scripts/validate_time_allocations.py
   python scripts/validate_certification_alignment.py
   ```
4. Optionally bundle everything for distribution (written to `build/delivery_packages/`):
   ```bash
   python scripts/create_delivery_package.py
   ```

## Exporting to Markdown

```python
from course import export_all_slides_to_markdown, get_module_slides
from instructor_materials.instructor_guide import (
    export_instructor_guide_to_markdown, get_instructor_tips_by_module, get_timing_for_module,
)
from instructor_materials.case_studies import export_case_studies_to_markdown, get_case_study_by_domain
from instructor_materials.optimization_examples import (
    export_optimization_examples_to_markdown, get_examples_by_category,
)

slides_md = export_all_slides_to_markdown()          # all 88 slides
module_3 = get_module_slides(3)                      # one module's Slide objects
tips = get_instructor_tips_by_module("module_3")
finance = get_case_study_by_domain("Finance")
```

---

[Course README](../README.md)
