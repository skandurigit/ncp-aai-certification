"""
Create course delivery package.

This script packages all course materials for delivery:
- Lecture materials (slides, speaker notes, diagrams)
- Jupyter notebooks
- Datasets
- Assessments (quizzes, exams, challenges)
- Study materials (guides, summaries, references)
- Instructor guide
"""

import sys
import json
import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict

# Add src to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.models.course_integration import CourseStructure


def load_course_structure() -> CourseStructure:
    """Load course structure from JSON file."""
    course_file = Path(__file__).parent.parent / "build" / "course_structure.json"
    
    if not course_file.exists():
        print(f"❌ Course structure file not found: {course_file}")
        print("   Run 'python scripts/build_course_structure.py' first")
        sys.exit(1)
    
    with open(course_file, 'r') as f:
        data = json.load(f)
    
    return CourseStructure(**data)


# Course content copied into the package, mirroring the repository layout
CONTENT_DIRS = ["course", "instructor_materials", "datasets"]
# Code and setup files needed to run the course content
SUPPORT_FILES = ["requirements.txt", "setup.py", "setup_course.py", ".env.example", "README.md"]
SUPPORT_DIRS = ["src", "scripts"]


def copy_course_content(source_dir: Path, package_dir: Path) -> Dict[str, int]:
    """Copy course content and supporting code; return file counts per directory."""
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", "*.egg-info")
    stats: Dict[str, int] = {}
    for name in CONTENT_DIRS + SUPPORT_DIRS:
        src = source_dir / name
        if src.exists():
            shutil.copytree(src, package_dir / name, ignore=ignore)
            stats[name] = sum(1 for f in (package_dir / name).rglob("*") if f.is_file())
    for name in SUPPORT_FILES:
        if (source_dir / name).exists():
            shutil.copy2(source_dir / name, package_dir / name)
    return stats


def create_instructor_guide(course: CourseStructure, package_dir: Path):
    """Create comprehensive instructor guide."""
    
    guide_content = f"""# Instructor Guide: {course.course_title}

## Course Overview

**Version:** {course.course_version}
**Total Duration:** {course.calculate_total_duration() / 60:.1f} hours ({course.calculate_total_duration()} minutes)
**Target Certification:** NVIDIA-Certified Professional: Agentic AI (NCP-AAI)
**Target Audience:** AI/ML professionals with 1-2 years of experience

## Course Objectives

This course prepares students for the NCP-AAI certification exam with primary focus on:
- Evaluation and Tuning (13% of exam)
- Knowledge Integration and Data Handling (10% of exam)
- Supporting coverage of Agent Development and Architecture

## Module Structure

"""
    
    for module in course.modules:
        allocation = module.calculate_time_allocation()
        prereqs = course.get_prerequisites(module.module_number)
        prereq_str = f" (Prerequisites: Modules {', '.join([str(p.module_number) for p in prereqs])})" if prereqs else ""
        
        guide_content += f"""
### Module {module.module_number}: {module.title}

**Duration:** {module.duration_minutes} minutes ({module.duration_minutes / 60:.1f} hours)
**Time Allocation:** {allocation['lecture']:.0f}% Lecture / {allocation['hands_on']:.0f}% Hands-On / {allocation['discussion']:.0f}% Discussion{prereq_str}

**Learning Objectives:**
"""
        for obj in module.learning_objectives:
            guide_content += f"- {obj}\n"
        
        guide_content += "\n**Exam Domain Mapping:**\n"
        for domain, weight in module.exam_domain_mapping.items():
            guide_content += f"- {domain} ({weight}%)\n"
        
        guide_content += "\n**Delivery Tips:**\n"
        guide_content += f"- Lecture/Demo: {module.lecture_time_minutes} minutes\n"
        guide_content += f"- Hands-On Practice: {module.hands_on_time_minutes} minutes\n"
        guide_content += f"- Discussion/Q&A: {module.discussion_time_minutes} minutes\n"
        
        # Add cross-references
        refs_from = course.get_cross_references_from(module.module_number)
        refs_to = course.get_cross_references_to(module.module_number)
        
        if refs_from or refs_to:
            guide_content += "\n**Cross-References:**\n"
            if refs_from:
                guide_content += "- References to other modules:\n"
                for ref in refs_from:
                    guide_content += f"  - Module {ref.target_module}: {ref.description}\n"
            if refs_to:
                guide_content += "- Referenced by other modules:\n"
                for ref in refs_to:
                    guide_content += f"  - Module {ref.source_module}: {ref.description}\n"
        
        guide_content += "\n---\n"
    
    # Add navigation paths
    guide_content += """
## Learning Paths

The course supports multiple learning paths for different student needs:

"""
    
    for path in course.navigation_paths:
        sequence_str = ' → '.join([str(n) for n in path.module_sequence])
        guide_content += f"""
### {path.path_name}

**Target Audience:** {path.target_audience}
**Estimated Duration:** {path.estimated_hours} hours
**Module Sequence:** {sequence_str}

{path.description}

"""
    
    # Add terminology reference
    guide_content += """
## Key Terminology

Students should master these terms throughout the course:

"""
    
    for i in range(1, 8):
        terms = course.get_terminology_by_module(i)
        if terms:
            guide_content += f"\n**Module {i}:**\n"
            for term in terms:
                guide_content += f"- **{term.term}**: {term.definition}\n"
                if term.aliases:
                    guide_content += f"  - Also known as: {', '.join(term.aliases)}\n"
    
    # Add delivery recommendations
    guide_content += """
## Delivery Recommendations

### Time Management

- **Lecture/Demo (40%):** Focus on concepts, demonstrations, and examples
- **Hands-On Practice (50%):** Students work through notebooks and exercises
- **Discussion/Q&A (10%):** Address questions, clarify concepts, share insights

### Teaching Strategies

1. **Start with Motivation:** Begin each module with real-world problems
2. **Hands-On First:** Let students experiment before explaining theory
3. **Intentional Bugs:** Notebooks include bugs for debugging practice
4. **Open-Ended Exercises:** Multiple valid solutions encourage exploration
5. **Certification Focus:** Regularly reference exam domains and requirements

### Common Student Questions

**Module 1-2:**
- "When should I use BM25 vs. semantic search?"
- "How do I choose the right embedding model?"
- "What chunk size should I use?"

**Module 3-4:**
- "How do I know if retrieval or generation is failing?"
- "How many examples should I include in prompts?"
- "How do I validate synthetic data quality?"

**Module 5-6:**
- "Why can't I use BLEU or F1 scores for RAG?"
- "How do I interpret faithfulness scores?"
- "Can I apply Ragas to non-RAG systems?"

**Module 7:**
- "How do I monitor RAG systems in production?"
- "What's the cost-accuracy trade-off?"
- "How do I handle regulatory compliance?"

### Technical Setup

Ensure students have:
- Python 3.10+ installed
- JupyterLab environment configured
- NVIDIA API keys (provide instructions)
- All dependencies installed (requirements.txt)
- Datasets pre-loaded

### Troubleshooting

Common issues and solutions:
- **API Rate Limits:** Use retry logic with exponential backoff
- **Memory Issues:** Reduce batch sizes, use streaming
- **Slow Embeddings:** Cache embeddings, use smaller models for testing
- **Missing Dependencies:** Provide requirements.txt and setup script

## Assessment Guidelines

### Module Quizzes
- 5-10 questions per module
- Mix of conceptual and applied questions
- Immediate feedback with explanations

### Hands-On Challenges
- Open-ended exercises
- Evaluation rubrics provided
- Multiple valid solutions

### Mock Certification Exam
- 60-70 questions
- 120-minute time limit
- Mirrors actual NCP-AAI exam format
- Detailed explanations for all answers

## Resources

### For Instructors
- Slide decks with speaker notes
- Case studies and examples
- Timing guidance for each section
- Common student questions and answers

### For Students
- Jupyter notebooks with exercises
- Datasets (USC Course Catalog, Amnesty Q&A)
- Study guides and concept summaries
- Practice questions and mock exam
- Recommended reading list

## Support

For questions or issues:
- Technical support: [support email]
- Course updates: [GitHub repository]
- Community forum: [forum link]
- NVIDIA certification: https://www.nvidia.com/en-us/training/certification/

---

**Last Updated:** {datetime.now().strftime("%Y-%m-%d")}
**Course Version:** {course.course_version}
"""
    
    # Write instructor guide
    guide_file = package_dir / "instructor_materials" / "INSTRUCTOR_GUIDE.md"
    with open(guide_file, 'w') as f:
        f.write(guide_content)
    
    return guide_file


def create_package_manifest(course: CourseStructure, package_dir: Path, stats: Dict):
    """Create manifest file listing all package contents."""
    
    manifest = {
        "course_title": course.course_title,
        "course_version": course.course_version,
        "package_date": datetime.now().isoformat(),
        "total_duration_hours": course.calculate_total_duration() / 60,
        "module_count": len(course.modules),
        "contents": stats,
        "modules": [
            {
                "number": m.module_number,
                "title": m.title,
                "duration_minutes": m.duration_minutes,
                "exam_domains": list(m.exam_domain_mapping.keys())
            }
            for m in course.modules
        ],
        "navigation_paths": [
            {
                "name": p.path_name,
                "sequence": p.module_sequence,
                "estimated_hours": p.estimated_hours
            }
            for p in course.navigation_paths
        ]
    }
    
    manifest_file = package_dir / "MANIFEST.json"
    with open(manifest_file, 'w') as f:
        json.dump(manifest, f, indent=2)
    
    return manifest_file


def create_readme(course: CourseStructure, package_dir: Path):
    """Create README for the delivery package."""
    
    readme_content = f"""# {course.course_title} - Delivery Package

**Version:** {course.course_version}
**Package Date:** {datetime.now().strftime("%Y-%m-%d")}

## Contents

This delivery package contains all materials needed to deliver the "{course.course_title}" course.

### Directory Structure

```
delivery_package/
├── course/                 # Learners: modules 1-7, final assessment, exam prep
├── instructor_materials/   # Instructor guides, case studies, dry-run checklist
├── datasets/               # Course datasets (USC Catalog, Amnesty Q&A)
├── src/  scripts/          # Supporting code and setup/validation scripts
├── course_structure.json  # Course structure (modules, dependencies, paths)
├── MANIFEST.json          # Package contents manifest
└── README.md              # This file
```

## Course Overview

**Total Duration:** {course.calculate_total_duration() / 60:.1f} hours
**Modules:** {len(course.modules)}
**Target Certification:** NVIDIA-Certified Professional: Agentic AI (NCP-AAI)

### Modules

"""
    
    for module in course.modules:
        readme_content += f"{module.module_number}. {module.title} ({module.duration_minutes}min)\n"
    
    readme_content += f"""
## Quick Start

### For Instructors

1. Review the **Instructor Guide** in `instructor_materials/INSTRUCTOR_GUIDE.md`
2. Work through each module folder in `course/` (each has a README)
3. Run every notebook before delivery
4. Review assessment rubrics in the module quizzes and `course/final_assessment/`

### For Students

1. Follow the setup steps in `README.md`
2. Start with `course/README.md`

## Technical Requirements

- Python 3.10 or higher
- JupyterLab
- NVIDIA API key (for NIM access)
- 8GB RAM minimum
- Internet connection for API access

## Support

- Course documentation: See `README.md` and `instructor_materials/`
- Technical issues: [support contact]
- Course updates: [repository link]

## License

[License information]

---

**Package Version:** {course.course_version}
**Last Updated:** {datetime.now().strftime("%Y-%m-%d")}
"""
    
    readme_file = package_dir / "README.md"
    with open(readme_file, 'w') as f:
        f.write(readme_content)
    
    return readme_file


def create_delivery_package() -> Path:
    """Create complete delivery package."""
    
    print("Creating course delivery package...\n")
    
    # Load course structure
    course = load_course_structure()
    print(f"✓ Loaded course structure: {course.course_title}")
    print(f"  Version: {course.course_version}")
    print(f"  Modules: {len(course.modules)}")
    print(f"  Duration: {course.calculate_total_duration() / 60:.1f} hours\n")
    
    # Create package directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    package_name = f"rag_evaluation_course_delivery_{timestamp}"
    package_dir = Path(__file__).parent.parent / "build" / "delivery_packages" / package_name
    
    print(f"Creating package directory: {package_dir}\n")
    package_dir.mkdir(parents=True)
    
    source_dir = Path(__file__).parent.parent
    
    print("Copying course materials...")
    stats = copy_course_content(source_dir, package_dir)
    for name, count in stats.items():
        print(f"  ✓ {name}/: {count} files")
    
    print("\nCreating package documentation...")
    
    # Create instructor guide
    guide_file = create_instructor_guide(course, package_dir)
    print(f"  ✓ Instructor guide: {guide_file.name}")
    
    # Create manifest
    manifest_file = create_package_manifest(course, package_dir, stats)
    print(f"  ✓ Package manifest: {manifest_file.name}")
    
    # Create README
    readme_file = create_readme(course, package_dir)
    print(f"  ✓ Package README: {readme_file.name}")
    
    # Copy course structure
    shutil.copy2(
        source_dir / "build" / "course_structure.json",
        package_dir / "course_structure.json"
    )
    print(f"  ✓ Course structure: course_structure.json")
    
    print(f"\n{'='*80}")
    print(f"✓ DELIVERY PACKAGE CREATED SUCCESSFULLY")
    print(f"{'='*80}")
    print(f"\nPackage location: {package_dir}")
    print(f"Package size: {sum(f.stat().st_size for f in package_dir.rglob('*') if f.is_file()) / 1024 / 1024:.2f} MB")
    print(f"\nTo use this package:")
    print(f"  1. Review {package_dir / 'README.md'}")
    print(f"  2. Read {package_dir / 'instructor_materials' / 'INSTRUCTOR_GUIDE.md'}")
    print(f"  3. Test notebooks and materials before delivery")
    print(f"\n")
    
    return package_dir


def main():
    """Main entry point."""
    
    try:
        create_delivery_package()
        return 0
    except Exception as e:
        print(f"\n❌ Error creating delivery package: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
