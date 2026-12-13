# Module 4 lecture notes

## Module info

### Module number

4

### Title

Synthetic Test Data Generation

### Duration minutes

90

### Learning objectives

- Understand test-driven development principles for LLMs and RAG systems
- Master LLM-based synthetic data generation using NVIDIA Nemotron-4-340B
- Apply prompt engineering techniques with 3-5 example optimal pattern
- Generate domain-specific queries reflecting realistic user behavior
- Validate and filter synthetic data for quality assurance

### Exam domains

#### Evaluation and tuning

0.13

#### Agent development

0.15

## Tdd concepts

### Concept name

Test-Driven Development for RAG

### Definition

Test-driven development (TDD) for RAG systems means creating comprehensive 
test datasets BEFORE deploying to production. Unlike traditional software where 
you write tests for deterministic functions, RAG systems require test sets that 
capture the diversity and complexity of real user queries.

### Importance

RAG systems are non-deterministic and context-dependent. Without proper test 
data, you cannot:
- Measure baseline performance
- Detect regressions when making changes
- Compare different retrieval or generation strategies
- Validate that the system works for edge cases

Production failures in RAG are expensive and damage user trust.

### Example

Example: A university RAG system for course information

Without TDD:
- Deploy system with general embeddings
- Users complain about irrelevant results
- No baseline to measure improvements
- Trial-and-error optimization

With TDD:
- Generate 100+ synthetic student queries before deployment
- Measure baseline retrieval accuracy: 65%
- Test different embedding models
- Validate improvement to 85% before production

### Common pitfall

Treating RAG evaluation as optional or post-deployment only

### Concept name

Why Manual Test Data is Insufficient

### Definition

Manually creating test queries is time-consuming, biased toward obvious cases,
and cannot scale to cover the diversity of real user behavior. A production RAG
system may receive thousands of unique query patterns.

### Importance

Manual test data limitations:
- Developer bias: You create queries you know the system can handle
- Limited coverage: 10-20 manual queries vs. 1000+ real query patterns
- Time-intensive: Hours to create what LLMs generate in minutes
- Static: Doesn't evolve as your knowledge base changes

### Example

Manual approach:
Query 1: "What is the prerequisite for CSCI 567?"
Query 2: "When is CSCI 567 offered?"
Query 3: "Who teaches CSCI 567?"

Result: All queries follow same pattern, miss edge cases like:
- "I want to take machine learning but I only know Python, what should I do?"
- "Which AI courses don't require linear algebra?"
- "What's the easiest way to fulfill my CS elective requirement?"

### Common pitfall

Creating test queries that are too similar to each other

### Concept name

LLM-Based Synthetic Data Generation

### Definition

Using large language models (LLMs) to automatically generate diverse, realistic
test queries based on your knowledge base. The LLM acts as a "user simulator"
that creates questions a real user might ask.

### Importance

LLM-based generation provides:
- Scale: Generate 100s-1000s of queries in minutes
- Diversity: Different phrasings, complexity levels, query types
- Domain adaptation: Queries reflect your specific knowledge base
- Continuous generation: Create new test sets as data evolves

### Example

Input: USC Course Catalog (1000 courses)
LLM: NVIDIA Nemotron-4-340B

Generated queries (diverse patterns):
1. "What programming languages do I need to know for the computer vision course?"
2. "I'm interested in both AI and databases, which courses overlap?"
3. "Are there any 2-unit courses that count toward the CS major?"
4. "Which professors are known for being good at explaining difficult concepts?"
5. "What's the typical workload for graduate-level systems courses?"

Notice: Different complexity, specificity, and user intent

### Common pitfall

Using generic LLMs without domain-specific steering

## Prompt engineering

### Concept name

The 3-5 Example Optimal Pattern

### Definition

Research and practice show that providing exactly 3-5 examples in your prompt
achieves the best balance between steering the LLM's behavior and avoiding
overfitting to specific patterns.

### Importance

Why 3-5 examples?
- Too few (0-2): LLM generates generic, unfocused queries
- Optimal (3-5): LLM learns the pattern without memorizing
- Too many (6+): LLM overfits, generates near-copies of examples

This is the "Goldilocks zone" for few-shot learning.

### Example

BEFORE (0 examples - over-generic):
Prompt: "Generate questions about USC courses"

Output:
- "What courses are available?"
- "Tell me about computer science"
- "What is the curriculum?"

AFTER (4 examples - domain-specific):
Prompt: "Generate questions like these:
1. 'I need a course that covers both theory and implementation of neural networks'
2. 'Which database course has the most hands-on projects?'
3. 'Are there any courses that combine NLP and computer vision?'
4. 'What's the prerequisite chain to get to advanced robotics?'

Generate similar questions."

Output:
- "I want to learn reinforcement learning but I'm weak at math, what should I take first?"
- "Which courses let me work with real industry datasets?"
- "Are there any cross-listed courses between CS and business?"

### Common pitfall

Providing too many examples (6+) leading to repetitive outputs

### Concept name

Extreme Specificity Principle

### Definition

Write prompts as if explaining to someone with no context about your domain.
Be explicit about query style, length, complexity, user persona, and what NOT
to generate.

### Importance

LLMs are powerful but need clear guidance. Vague prompts like "generate questions"
produce vague results. Specific prompts produce targeted, useful test data.

### Example

VAGUE PROMPT:
"Generate questions about courses"

SPECIFIC PROMPT:
'''
You are simulating a USC undergraduate student planning their schedule.
Generate questions that:
- Are 10-25 words long
- Focus on practical concerns (workload, prerequisites, career relevance)
- Use casual, student-like language
- Ask about course selection, not general university policies

DO NOT generate:
- Questions about admissions or tuition
- Philosophical questions about education
- Questions answerable by the course title alone

Examples:
[3-5 examples here]
'''

Result: Focused, realistic student queries

### Common pitfall

Assuming the LLM knows your domain context

### Concept name

Explicit Negative Examples

### Definition

Explicitly state what you DON'T want the LLM to generate. This prevents
common failure modes like overly generic or off-topic queries.

### Importance

Without negative examples, LLMs often generate:
- Philosophical questions ("What is the meaning of education?")
- Overly broad questions ("Tell me about computer science")
- Off-domain questions ("How do I apply to USC?")

Negative examples act as guardrails.

### Example

WITHOUT NEGATIVES:
Generated: "What is the purpose of higher education?"
Generated: "How has computer science evolved over time?"
Generated: "What makes a good university?"

WITH NEGATIVES:
Prompt addition:
'''
DO NOT generate:
- Philosophical or abstract questions
- Historical questions about the field
- Questions about university rankings or reputation
- Questions that don't require the course catalog to answer
'''

Generated: "Which courses cover distributed systems and have group projects?"
Generated: "I'm interested in AI safety, what's the course progression?"
Generated: "Do any courses teach Rust or Go instead of just C++?"

### Common pitfall

Only providing positive examples without constraints

### Concept name

User Persona Specification

### Definition

Define the specific type of user whose queries you're simulating. Different
personas ask different types of questions.

### Importance

A prospective student asks different questions than:
- Current undergraduate planning next semester
- Graduate student looking for research opportunities
- Industry professional seeking specific skills
- Academic advisor helping students

Persona clarity = query relevance

### Example

PERSONA 1: Undergraduate CS major (junior year)
Generated queries:
- "I need one more elective, what's interesting but not too time-consuming?"
- "Which courses will help me prepare for software engineering interviews?"
- "Can I take graduate courses as an undergrad?"

PERSONA 2: Prospective graduate student
Generated queries:
- "Which faculty members work on computer vision and are taking students?"
- "What's the typical course load for first-year PhD students?"
- "Are there courses that combine machine learning with robotics?"

Same knowledge base, different query patterns based on persona.

### Common pitfall

Mixing multiple personas in one generation run

## Nemotron concepts

### Concept name

NVIDIA Nemotron-4-340B Overview

### Definition

Nemotron-4-340B is NVIDIA's large language model optimized for synthetic data
generation. It's specifically trained to follow complex instructions and generate
diverse, high-quality outputs for training and evaluation purposes.

### Importance

Why Nemotron for synthetic data:
- Instruction following: Better at adhering to complex prompt constraints
- Diversity: Generates more varied outputs than general-purpose LLMs
- Quality: Produces coherent, realistic queries
- Scale: Can generate thousands of queries efficiently
- NVIDIA ecosystem: Integrates with NIM for easy deployment

### Example

Nemotron-4-340B via NVIDIA NIM:

Input: Prompt with 4 examples of student queries + USC course catalog context
Output: 100 diverse, realistic student questions in 2 minutes

Quality metrics:
- 95% queries are domain-relevant
- 80% queries require course catalog to answer
- 70% queries show realistic student concerns
- Low repetition rate (< 5% near-duplicates)

### Common pitfall

Using general-purpose LLMs not optimized for data generation

### Concept name

Synthesizer Types in Ragas

### Definition

Ragas provides different synthesizer types that generate different query patterns:
- AbstractQuerySynthesizer: High-level, conceptual questions
- SpecificQuerySynthesizer: Detailed, fact-seeking questions
- ReasoningQuerySynthesizer: Multi-hop reasoning questions

### Importance

Real users ask different types of questions. Using multiple synthesizers ensures
your test set covers:
- Simple fact lookup ("When is CSCI 567 offered?")
- Conceptual understanding ("What's the difference between ML and AI courses?")
- Complex reasoning ("What's the fastest path to take advanced robotics?")

### Example

AbstractQuerySynthesizer:
- "What are the main areas of focus in the CS curriculum?"
- "How do the systems courses build on each other?"

SpecificQuerySynthesizer:
- "What is the prerequisite for CSCI 567?"
- "How many units is CSCI 402?"

ReasoningQuerySynthesizer:
- "If I want to specialize in AI but I'm weak at math, what's my course path?"
- "Which courses would prepare me for both backend and ML engineering roles?"

### Common pitfall

Using only one synthesizer type, missing query diversity

### Concept name

Mixing Synthesizers (50-50 Strategy)

### Definition

Combining multiple synthesizers in equal proportions (e.g., 50% specific, 50%
reasoning) creates a balanced test set that reflects real user query distribution.

### Importance

Production RAG systems face diverse query types. A test set with only simple
queries won't catch failures on complex reasoning. A test set with only complex
queries won't catch simple fact-lookup failures.

50-50 mixing is a good starting point; adjust based on your actual query logs.

### Example

Test set generation strategy:

Generate 100 queries:
- 50 from SpecificQuerySynthesizer (fact lookup)
- 50 from ReasoningQuerySynthesizer (multi-hop)

Result: Balanced coverage
- Tests simple retrieval accuracy
- Tests complex reasoning capability
- Reflects realistic query distribution

Alternative: 40-30-30 (Specific-Reasoning-Abstract) based on query logs

### Common pitfall

Not analyzing actual user query distribution before mixing

## Quality validation

### Concept name

Quality Metrics for Synthetic Data

### Definition

Not all generated queries are useful. Quality validation ensures your test set
contains realistic, answerable, diverse queries that actually test your RAG system.

### Importance

Poor quality synthetic data leads to:
- False confidence (passing tests that don't reflect reality)
- Missed bugs (not testing actual failure modes)
- Wasted compute (evaluating on irrelevant queries)

Quality validation is essential, not optional.

### Example

Quality metrics to check:

1. Domain Relevance: Does query relate to your knowledge base?
   Good: "Which courses cover neural networks?"
   Bad: "What's the weather like in Los Angeles?"

2. Answerability: Can your knowledge base answer this?
   Good: "What are the prerequisites for CSCI 567?"
   Bad: "What will future AI courses look like in 2030?"

3. Specificity: Is query specific enough to be useful?
   Good: "Which database course has the most hands-on projects?"
   Bad: "Tell me about courses"

4. Diversity: Are queries sufficiently different?
   Good: Mix of fact-lookup, comparison, reasoning
   Bad: All queries follow same template

### Common pitfall

Skipping quality validation and using all generated queries

### Concept name

Filtering Strategies

### Definition

Automated and manual filtering to remove low-quality queries from your test set.
Typical filtering removes 10-30% of generated queries.

### Importance

Filtering improves test set quality:
- Removes off-topic queries
- Eliminates unanswerable questions
- Reduces near-duplicates
- Ensures minimum complexity threshold

### Example

Filtering pipeline:

1. Keyword filtering: Remove queries with banned terms
   Remove: "weather", "admission", "tuition" (off-topic)

2. Length filtering: Remove too short or too long
   Remove: < 5 words or > 50 words

3. Similarity filtering: Remove near-duplicates
   Remove: Queries with > 90% semantic similarity

4. Answerability check: Use LLM to verify
   Prompt: "Can this question be answered using course catalog? Yes/No"
   Remove: Questions marked "No"

Result: 100 generated → 75 high-quality queries after filtering

### Common pitfall

Over-filtering and losing valuable edge cases

## Before after examples

### Example 1

#### Title

From Generic to Domain-Specific

#### Before

##### Prompt

Generate questions about courses

##### Output

- What courses are available?
- Tell me about computer science
- What is the curriculum?
- How do I enroll?
- What are the requirements?

##### Problems

- Too generic and broad
- Not specific to USC course catalog
- Mix of different question types
- Some unanswerable with course data

#### After

##### Prompt

You are simulating a USC undergraduate CS student planning their schedule.

Generate questions that:
- Focus on course selection, prerequisites, and scheduling
- Use casual student language
- Are 10-25 words long
- Require the course catalog to answer

DO NOT generate questions about:
- Admissions or tuition
- General university policies
- Abstract educational philosophy

Examples:
1. "I want to take machine learning but I only know Python, what should I do?"
2. "Which database course has the most hands-on projects?"
3. "Are there any 2-unit courses that count toward the CS major?"
4. "What's the typical workload for graduate-level systems courses?"

Generate 5 similar questions.

##### Output

- I'm interested in both AI and security, which courses overlap?
- Which professors are known for being good at explaining difficult concepts?
- Can I take the computer vision course without linear algebra?
- What's the prerequisite chain to get to advanced robotics?
- Are there any courses that teach Rust or Go instead of C++?

##### Improvements

- Domain-specific (USC CS courses)
- Realistic student concerns
- Appropriate length and complexity
- All answerable with course catalog

### Example 2

#### Title

From Philosophical to Practical

#### Before

##### Prompt

Generate questions a student might ask about education

##### Output

- What is the purpose of higher education?
- How has computer science evolved over time?
- What makes a good university?
- Why is learning important?
- What are the benefits of a CS degree?

##### Problems

- Philosophical, not practical
- Don't require course catalog
- Too abstract for RAG system
- Not actionable for students

#### After

##### Prompt

You are simulating a USC CS student making practical course decisions.

Generate questions about:
- Specific courses and their content
- Prerequisites and course sequences
- Workload and difficulty
- Career preparation

DO NOT generate:
- Philosophical questions about education
- Historical questions about CS
- Questions about university reputation

Examples:
1. "Which courses will help me prepare for software engineering interviews?"
2. "I need one more elective, what's interesting but not too time-consuming?"
3. "Do any courses teach modern web frameworks like React?"
4. "What's the difference between CSCI 570 and CSCI 670?"

Generate 5 similar questions.

##### Output

- Which courses cover distributed systems and have group projects?
- I'm interested in AI safety, what's the course progression?
- Are there any courses that combine NLP and computer vision?
- What programming languages do I need to know for the systems track?
- Which courses have the best industry connections for internships?

##### Improvements

- Practical, actionable questions
- Require specific course information
- Reflect real student decision-making
- Testable with RAG system

### Example 3

#### Title

Adding Persona Specificity

#### Before

##### Prompt

Generate questions about USC courses with these examples:
1. What courses are available?
2. When is the class offered?
3. Who teaches this course?

##### Output

- What courses are available in computer science?
- When is CSCI 567 offered?
- Who teaches CSCI 402?
- What courses are available in fall?
- When is the machine learning class?

##### Problems

- All follow same template
- No diversity in query types
- Missing student context
- Too simple, not realistic

#### After

##### Prompt

You are simulating a USC junior CS major who:
- Has completed core requirements (data structures, algorithms)
- Is planning their senior year
- Wants to specialize in AI/ML
- Is concerned about workload balance

Generate questions that reflect this student's planning process.

Examples:
1. "I want to take 3 AI courses next semester, is that too much?"
2. "Which ML course should I take first: 567 or 570?"
3. "Can I substitute a stats course for a CS elective?"
4. "Are there any AI courses that don't require heavy math?"

Generate 5 similar questions.

##### Output

- I'm taking 567 and 570 together, will the workload overlap?
- Which AI course has the best project for my portfolio?
- Can I take graduate-level ML courses as an undergrad?
- I'm weak at probability, should I take a stats course before ML?
- Which professors in AI are known for good mentorship?

##### Improvements

- Persona-driven queries
- Realistic planning concerns
- Diverse question types
- Context-aware (junior, AI focus)

## Summary

Module 4: Synthetic Test Data Generation - Key Takeaways

1. Test-Driven Development for RAG:
   - Create test datasets BEFORE production deployment
   - Manual test data is insufficient for scale and diversity
   - LLM-based generation provides scalable, diverse test sets

2. The 3-5 Example Optimal Pattern:
   - 3-5 examples achieve best steering without overfitting
   - Too few = generic outputs, too many = repetitive outputs
   - This is the "Goldilocks zone" for few-shot learning

3. Prompt Engineering Principles:
   - Extreme Specificity: Write as if explaining to a child
   - Explicit Negatives: State what NOT to generate
   - User Personas: Define who you're simulating
   - Iterative Validation: Test and refine prompts

4. NVIDIA Nemotron-4-340B:
   - Optimized for synthetic data generation
   - Better instruction following than general LLMs
   - Integrates with NVIDIA NIM ecosystem

5. Quality Validation:
   - Not all generated queries are useful
   - Filter for domain relevance, answerability, specificity
   - Typical filtering removes 10-30% of generated queries
   - Quality > Quantity for test sets

6. Synthesizer Mixing:
   - Use multiple synthesizer types (Specific, Reasoning, Abstract)
   - 50-50 mixing is a good starting point
   - Adjust based on actual user query distribution

Common Pitfalls to Avoid:
- Over-generic prompts without domain context
- Using only 1-2 examples or 6+ examples
- Skipping quality validation
- Using single synthesizer type
- Not defining user personas
- Treating evaluation as optional

Next Steps:
- Notebook 1: Generate baseline synthetic data (out-of-the-box)
- Notebook 2: Customize prompts for domain-specific queries
- Practice: Iterate on prompts to improve quality
