# End-to-End RAG System Evaluation Capstone Project

Build and evaluate a complete RAG system for a domain of your choice.
This capstone project demonstrates your mastery of RAG evaluation concepts,
synthetic data generation, metric implementation, and production considerations.

## Learning objectives

- Design and implement an end-to-end RAG system for a specific domain
- Generate domain-specific synthetic test data using prompt engineering
- Implement comprehensive evaluation pipeline with Ragas and custom metrics
- Analyze evaluation results and provide actionable optimization insights
- Address production deployment considerations including monitoring and compliance

## Requirements

### Domain selection and problem definition

#### Description

Select a domain and define the RAG use case

#### Deliverables

- Domain description (e.g., healthcare, finance, legal, education)
- Problem statement: What questions will the RAG system answer?
- User persona definition: Who will use this system?
- Success criteria: What makes a good answer in this domain?
- Dataset description: What knowledge base will you use?

#### Points

10

### Rag system implementation

#### Description

Build a complete RAG pipeline

#### Deliverables

- Retrieval component with appropriate embedding model selection
- Vector store configuration optimized for your domain
- Chunking strategy with justification for chunk size
- Augmentation logic for context preparation
- Generation component using NVIDIA NIM or equivalent
- End-to-end pipeline integration

#### Points

25

### Synthetic test data generation

#### Description

Generate domain-specific test data

#### Deliverables

- Baseline synthetic data generation using Nemotron or equivalent
- Custom prompt engineering with 3-5 examples
- Domain-specific query generation reflecting realistic user needs
- Quality validation and filtering strategy
- Test set of at least 50 question-answer pairs
- Before/after comparison showing prompt engineering improvements

#### Points

20

### Comprehensive evaluation pipeline

#### Description

Implement evaluation metrics and analysis

#### Deliverables

- Ragas evaluation implementation with standard metrics
- At least one customized metric with modified prompts
- At least one custom metric created from scratch
- Component-level evaluation (retrieval vs generation)
- Evaluation results with detailed analysis
- Actionable optimization insights based on metrics

#### Points

25

### Production deployment considerations

#### Description

Address production-ready requirements

#### Deliverables

- Error handling and graceful degradation strategy
- Performance profiling (latency, throughput)
- Cost-efficiency analysis
- Monitoring and observability plan
- Compliance considerations (if applicable: GDPR, HIPAA, etc.)
- Continuous evaluation strategy

#### Points

10

### Documentation and presentation

#### Description

Document your work and present findings

#### Deliverables

- README with project overview and setup instructions
- Architecture diagram showing RAG pipeline components
- Evaluation results summary with visualizations
- Lessons learned and optimization recommendations
- Code documentation and comments
- 5-10 minute presentation (slides or video)

#### Points

10

## Domain selection guidance

### Recommended domains

#### Domain

Healthcare

#### Description

Medical literature search, diagnosis support, patient education

#### Considerations

- HIPAA compliance required
- Domain-specific medical embeddings recommended
- High accuracy requirements
- Specialized terminology

#### Example use cases

- Medical literature Q&A for clinicians
- Patient education chatbot
- Clinical trial matching

#### Domain

Finance

#### Description

Financial document analysis, investment research, compliance

#### Considerations

- Regulatory compliance (SEC, FINRA)
- Temporal data handling (time-sensitive information)
- High precision requirements
- Financial terminology and calculations

#### Example use cases

- Earnings report analysis
- Investment research assistant
- Regulatory compliance checker

#### Domain

Legal

#### Description

Legal document search, case law research, contract analysis

#### Considerations

- Citation accuracy critical
- Complex document structures
- Precedent and temporal relationships
- Legal terminology

#### Example use cases

- Case law research assistant
- Contract review and analysis
- Legal precedent finder

#### Domain

Education

#### Description

Course materials, tutoring, curriculum development

#### Considerations

- Age-appropriate language
- Pedagogical considerations
- Multiple difficulty levels
- Learning progression

#### Example use cases

- Intelligent tutoring system
- Course material Q&A
- Homework help assistant

#### Domain

E-commerce

#### Description

Product search, recommendations, customer support

#### Considerations

- Product catalog structure
- User intent understanding
- Personalization
- Real-time inventory

#### Example use cases

- Product recommendation engine
- Customer support chatbot
- Product comparison assistant

#### Domain

Software Development

#### Description

Code search, documentation, debugging assistance

#### Considerations

- Code-specific embeddings
- Syntax highlighting and formatting
- Version control integration
- Multiple programming languages

#### Example use cases

- Code documentation search
- API usage examples
- Debugging assistant

### Selection criteria

- Choose a domain you're familiar with or interested in learning
- Ensure you have access to a suitable dataset (public or synthetic)
- Consider the complexity appropriate for a capstone project
- Think about unique evaluation challenges in your domain
- Consider production deployment requirements

### Dataset sources

- Public datasets: Hugging Face, Kaggle, UCI ML Repository
- Academic datasets: ArXiv, PubMed, legal databases
- Synthetic datasets: Generate using LLMs
- Company datasets: Use with appropriate permissions
- Web scraping: Ensure compliance with terms of service

## Evaluation rubric

### Rubric id

capstone_rubric

### Criteria

#### Domain selection

##### Points

10

##### Description

Clear domain definition with well-defined problem and success criteria

##### Excellent

Comprehensive domain analysis with clear problem definition, user personas, and success criteria

##### Good

Clear domain and problem definition with basic success criteria

##### Needs improvement

Vague domain or problem definition lacking clear success criteria

#### Rag implementation

##### Points

25

##### Description

Complete RAG pipeline with appropriate component selection and configuration

##### Excellent

Well-architected RAG system with justified design decisions and optimized configuration

##### Good

Functional RAG system with reasonable component choices

##### Needs improvement

Incomplete RAG implementation or poor component choices

#### Synthetic data

##### Points

20

##### Description

High-quality domain-specific synthetic test data with effective prompt engineering

##### Excellent

Excellent prompt engineering with clear before/after improvements and realistic queries

##### Good

Functional synthetic data generation with some customization

##### Needs improvement

Generic synthetic data lacking domain specificity

#### Evaluation

##### Points

25

##### Description

Comprehensive evaluation with standard and custom metrics, detailed analysis

##### Excellent

Thorough evaluation with custom metrics, component-level analysis, and actionable insights

##### Good

Solid evaluation with standard metrics and basic analysis

##### Needs improvement

Incomplete evaluation or lack of meaningful analysis

#### Production considerations

##### Points

10

##### Description

Thoughtful consideration of production deployment requirements

##### Excellent

Comprehensive production plan with error handling, monitoring, and compliance

##### Good

Basic production considerations addressed

##### Needs improvement

Minimal or no production considerations

#### Documentation

##### Points

10

##### Description

Clear documentation and effective presentation of work

##### Excellent

Excellent documentation with clear diagrams, visualizations, and insights

##### Good

Adequate documentation covering key aspects

##### Needs improvement

Incomplete or unclear documentation

### Total points

100

### Passing score

70

### Grading scale

#### A (90-100)

Exceptional work demonstrating mastery of all concepts

#### B (80-89)

Strong work with good understanding of core concepts

#### C (70-79)

Satisfactory work meeting basic requirements

#### F (0-69)

Incomplete or inadequate work not meeting requirements

## Timeline

### Recommended duration

2-3 weeks

### Milestones

#### Week

1

#### Tasks

- Select domain and define problem
- Gather or create dataset
- Implement basic RAG pipeline
- Generate baseline synthetic data

#### Week

2

#### Tasks

- Optimize RAG components
- Implement custom prompt engineering
- Set up evaluation pipeline
- Run initial evaluations

#### Week

3

#### Tasks

- Implement custom metrics
- Analyze results and optimize
- Address production considerations
- Complete documentation and presentation

## Submission requirements

### Format

GitHub repository or ZIP file

### Required files

- README.md with project overview
- requirements.txt with dependencies
- Source code for RAG pipeline
- Jupyter notebook with evaluation results
- Synthetic test data (JSON or CSV)
- Evaluation results and analysis
- Architecture diagram (Mermaid or image)
- Presentation slides or video link

### Code requirements

- Python 3.10+ code with type hints
- Clear function and class documentation
- Modular code structure
- Error handling implemented
- Requirements.txt with all dependencies

## Example projects

### Title

Medical Literature Q&A System

### Domain

Healthcare

### Description

RAG system for answering clinical questions using PubMed abstracts

### Highlights

- Domain-specific medical embeddings (BioBERT)
- HIPAA compliance considerations
- Custom faithfulness metric for medical accuracy
- Temporal handling for recent research

### Title

Financial Earnings Analysis Assistant

### Domain

Finance

### Description

RAG system for analyzing company earnings reports

### Highlights

- Temporal data handling for quarterly reports
- Custom metric for numerical accuracy
- Regulatory compliance (SEC)
- Performance optimization for real-time queries

### Title

Legal Case Law Research Tool

### Domain

Legal

### Description

RAG system for finding relevant case law precedents

### Highlights

- Citation accuracy validation
- Temporal precedent relationships
- Custom metric for legal relevance
- Complex document structure handling

## Resources

- Course modules 1-7 for reference
- NVIDIA NIM documentation
- Ragas framework documentation
- Hugging Face datasets
- Course Slack channel for questions
- Office hours with instructors

## Faq

### Question

Can I work in a team?

### Answer

Yes, teams of 2-3 students are allowed. All team members must contribute equally and this should be documented.

### Question

What if I don't have access to a domain-specific dataset?

### Answer

You can use public datasets, create synthetic data, or use general datasets like Wikipedia. The key is demonstrating evaluation skills.

### Question

Do I need to deploy the system to production?

### Answer

No, but you should document production considerations and have a deployment plan.

### Question

Can I use frameworks other than Ragas?

### Answer

Yes, but you must justify your choice and demonstrate equivalent evaluation capabilities.

### Question

How detailed should the custom metrics be?

### Answer

Custom metrics should be well-documented with clear prompts, scoring rubrics, and validation on test cases.
