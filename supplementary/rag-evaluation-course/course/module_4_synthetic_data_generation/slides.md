# Module 4: Synthetic Test Data Generation

## Slide 1: Module 4: Synthetic Test Data Generation

Creating High-Quality Test Sets with LLMs

Learning Objectives:
• Understand test-driven development for RAG
• Generate synthetic test data with LLMs
• Master prompt engineering for data steering
• Validate and filter synthetic data quality
• Create domain-specific test sets

**Visual Notes:** Title slide with data generation workflow preview

**Speaker Notes:** 90-120 minute module. Critical for evaluation. Heavy on prompt engineering.

---

## Slide 2: Why Synthetic Test Data?

The Testing Challenge for RAG Systems

Problems with Manual Test Data:
• Time-consuming to create
• Limited coverage
• Expensive to maintain
• Doesn't scale

Benefits of Synthetic Data:
• Rapid generation (100s of questions in minutes)
• Comprehensive coverage
• Domain-specific customization
• Continuous evaluation support
• Cost-effective at scale

**Visual Notes:** Comparison chart: manual vs synthetic data creation

**Speaker Notes:** Synthetic data is not cheating - it's essential for production RAG systems.

---

## Slide 3: Test-Driven Development for LLMs

Applying TDD Principles to RAG

Traditional TDD:
1. Write test
2. Run test (fails)
3. Write code
4. Run test (passes)
5. Refactor

RAG TDD:
1. Generate test questions
2. Run RAG evaluation (baseline)
3. Improve RAG components
4. Run evaluation (improved)
5. Iterate


```mermaid
graph LR
    A[Generate Tests] --> B[Evaluate RAG]
    B --> C[Identify Failures]
    C --> D[Improve Components]
    D --> B
    
    style A fill:#e1f5ff
    style D fill:#e8f5e9
```


**Visual Notes:** TDD cycle diagram adapted for RAG

**Speaker Notes:** TDD mindset is crucial. Tests drive improvements, not just validate them.

---

## Slide 4: LLM-Based Synthetic Data Generation

Using LLMs to Create Test Questions

Process:
1. Provide source documents to LLM
2. Prompt LLM to generate questions
3. LLM produces questions + answers
4. Validate quality
5. Filter and refine

Key Models:
• NVIDIA Nemotron-4-340B (recommended)
• GPT-4, GPT-3.5
• Claude, Llama

Output Format: Question, Answer, Context, Metadata

**Visual Notes:** Data generation pipeline diagram

**Speaker Notes:** Nemotron-4-340B is optimized for this task. Part of NVIDIA ecosystem for certification.

---

## Slide 5: The Over-Generalization Problem

Common Pitfall: Generic Questions

Bad Example (Over-Generic):
❌ 'What is the meaning of life?'
❌ 'How does society function?'
❌ 'What are the philosophical implications?'

Good Example (Domain-Specific):
✓ 'What are the prerequisites for CSCI 567?'
✓ 'When does the Machine Learning course meet?'
✓ 'How many units is CSCI 567 worth?'

Root Cause: Insufficient prompt specificity

**Visual Notes:** Side-by-side comparison with red X and green checkmark

**Speaker Notes:** This is the #1 problem students face. Show real examples from USC dataset.

---

## Slide 6: Prompt Engineering for Data Generation

The Art and Science of Steering LLMs

Key Principles:
1. Extreme Specificity: Write as if explaining to a child
2. 3-5 Examples: Optimal number for steering
3. Explicit Negatives: State what NOT to generate
4. User Personas: Define realistic scenarios
5. Output Format: Specify exact structure

Example:
❌ 'Generate questions about courses'
✓ 'Generate 10 specific questions a USC student would ask
   about course prerequisites, schedules, and units.
   Do NOT generate philosophical or abstract questions.'

**Visual Notes:** Before/after prompt examples with annotations

**Speaker Notes:** This is critical content. Spend time on examples. Reference prompt engineering guidelines.

---

## Slide 7: The 3-5 Example Rule

Optimal Number of Examples for Steering

Research Findings:
• 0-1 examples: Insufficient steering
• 2 examples: Better, but still variable
• 3-5 examples: Optimal balance
• 6+ examples: Diminishing returns, overfitting risk

Why 3-5?
• Enough to establish pattern
• Not so many that LLM just copies
• Allows for variation and creativity
• Practical for prompt engineering

Best Practice: Start with 3, add up to 5 if needed

**Visual Notes:** Graph showing quality vs number of examples

**Speaker Notes:** This is empirically validated. Students should memorize this for certification.

---

## Slide 8: Domain-Specific Query Generation

Tailoring Questions to Your Use Case

Techniques:
• Define user persona (student, researcher, customer)
• Specify query types (factual, comparison, procedural)
• Include domain terminology
• Set complexity level
• Add constraints (length, style)

Example for USC Courses:
Persona: 'Undergraduate CS student planning schedule'
Query types: 'Prerequisites, schedules, workload'
Constraints: 'Specific course codes, concrete details'

Result: Student-focused, actionable questions

**Visual Notes:** Persona cards with example queries

**Speaker Notes:** Domain specificity is what makes synthetic data valuable. Generic data is useless.

---

## Slide 9: Quality Validation and Filtering

Ensuring High-Quality Test Data

Validation Checks:
• Answerability: Can question be answered from context?
• Specificity: Is question concrete and focused?
• Diversity: Do questions cover different aspects?
• Difficulty: Mix of easy, medium, hard questions
• Format: Proper structure and grammar

Filtering Strategies:
• Automated: Regex, keyword matching, length checks
• LLM-based: Use LLM to judge quality
• Manual: Human review of samples
• Hybrid: Combine automated + manual

**Visual Notes:** Quality validation pipeline diagram

**Speaker Notes:** Don't skip validation. Bad test data leads to misleading evaluation results.

---

## Slide 10: Synthesizer Types and Mixing

Different Synthesizers for Different Needs

Ragas Synthesizer Types:
• Specific Query: Concrete, factual questions
• Abstract Query: Conceptual, high-level questions
• Reasoning Query: Multi-step, complex questions

Mixing Strategy:
• 50% Specific + 50% Abstract (balanced)
• 70% Specific + 30% Reasoning (practical focus)
• Custom ratios based on use case

Implementation:
```python
mixed = mix_synthesizers([specific, abstract], [0.5, 0.5])
```

**Visual Notes:** Pie chart showing synthesizer mix ratios

**Speaker Notes:** Different use cases need different mixes. Experiment to find what works.

---

## Slide 11: Hands-On: Notebooks 3 & 4

Two-Part Exercise

Notebook 3: Baseline Generation
• Generate synthetic data out-of-the-box
• Use USC course catalog
• Observe over-generalization problems
• Identify quality issues

Notebook 4: Customized Generation
• Modify prompts with 3-5 examples
• Add domain-specific constraints
• Create student-focused questions
• Mix synthesizers
• Compare before/after quality

**Visual Notes:** Split screen showing both notebooks

**Speaker Notes:** Give 40-45 minutes total. This is the core skill. Encourage experimentation.

---

## Slide 12: Module 4 Summary

Key Takeaways:

✓ Synthetic data enables scalable RAG testing
✓ Over-generalization is the #1 problem
✓ Use 3-5 examples for optimal steering
✓ Be extremely specific in prompts
✓ Always validate and filter generated data

Next Module: RAG Evaluation Metrics and Frameworks
• LLM-as-a-Judge methodology
• Ragas framework deep dive
• Custom metric development

**Visual Notes:** Summary with prompt engineering checklist

**Speaker Notes:** This module is critical for certification. Ensure understanding before moving on.

---
