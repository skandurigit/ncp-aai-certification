# Certification study guide

NCP-AAI CERTIFICATION STUDY GUIDE
Course: Evaluating RAG and Semantic Search Systems

## EXAM OVERVIEW
Certification: NVIDIA-Certified Professional: Agentic AI (NCP-AAI)
Level: Professional (Intermediate)
Duration: 120 minutes
Questions: 60-70 questions
Prerequisites: 1-2 years AI/ML experience with production agentic AI

## COVERAGE LEVEL LEGEND
⭐⭐⭐ PRIMARY - Deep, comprehensive coverage (primary focus)
⭐⭐⭐ CORE - Comprehensive coverage (essential content)
⭐⭐ SUPPORTING - Significant coverage (important context)
⭐ CONTEXTUAL - Referenced/supporting (background)

## EXAM DOMAINS AND COURSE COVERAGE
⭐⭐⭐ Evaluation and Tuning
   Weight: 13.0% of exam
   Covered in: Module 4, Module 5, Module 6

⭐⭐⭐ Knowledge Integration and Data Handling
   Weight: 10.0% of exam
   Covered in: Module 1, Module 2, Module 6

⭐⭐ Agent Development
   Weight: 15.0% of exam
   Covered in: Module 3, Module 4, Module 5

⭐⭐ Agent Architecture and Design
   Weight: 15.0% of exam
   Covered in: Module 1, Module 3

⭐ Deployment and Scaling
   Weight: 13.0% of exam
   Covered in: Module 7

⭐ Run, Monitor, and Maintain
   Weight: 5.0% of exam
   Covered in: Module 7

⭐⭐ NVIDIA Platform Implementation
   Weight: 7.0% of exam
   Covered in: Module 2, Module 4

⭐ Cognition, Planning, and Memory
   Weight: 10.0% of exam
   Covered in: Module 3

⭐ Safety, Ethics, and Compliance
   Weight: 5.0% of exam
   Covered in: Module 7

⭐ Human-AI Interaction and Oversight
   Weight: 5.0% of exam
   Covered in: Module 7

## MODULE-BY-MODULE EXAM TOPIC MAPPING

## MODULE 1: Evolution of Search to RAG Systems
Primary Exam Domains:
  ⭐⭐ Agent Architecture and Design (15.0%) - ⭐⭐
Secondary Exam Domains:
  ⭐⭐⭐ Knowledge Integration and Data Handling (10.0%) - ⭐⭐⭐
Key Exam Topics Covered:
  - Classic search architecture (crawling, indexing, ranking)
  - BM25 vs semantic search comparison
  - Hybrid system design (BM25 + Vector + Re-ranking)
  - Search approach selection frameworks
  - RAG architecture foundations

## MODULE 2: Embeddings and Vector Stores
Primary Exam Domains:
  ⭐⭐⭐ Knowledge Integration and Data Handling (10.0%) - ⭐⭐⭐
Secondary Exam Domains:
  ⭐⭐ NVIDIA Platform Implementation (7.0%) - ⭐⭐
Key Exam Topics Covered:
  - Multi-dimensional similarity and embedding fundamentals
  - Domain-specific embedding models (code, finance, healthcare, multilingual)
  - NVIDIA NIM embedding models (NV-Embed-v2)
  - Vector store configuration and optimization
  - Chunking strategies for different data types
  - Tabular data transformation for embeddings

## MODULE 3: RAG Architecture and Component Analysis
Primary Exam Domains:
  ⭐⭐ Agent Architecture and Design (15.0%) - ⭐⭐
  ⭐⭐ Agent Development (15.0%) - ⭐⭐
Secondary Exam Domains:
  ⭐ Cognition, Planning, and Memory (10.0%) - ⭐
Key Exam Topics Covered:
  - Three-stage RAG pipeline (Retrieval → Augmentation → Generation)
  - Component-level failure diagnosis
  - Retrieval vs generation failure differentiation
  - Context relevance assessment
  - Response accuracy and faithfulness evaluation
  - Orchestration patterns and multi-step reasoning

## MODULE 4: Synthetic Test Data Generation
Primary Exam Domains:
  ⭐⭐⭐ Evaluation and Tuning (13.0%) - ⭐⭐⭐
  ⭐⭐ Agent Development (15.0%) - ⭐⭐
Secondary Exam Domains:
  ⭐⭐ NVIDIA Platform Implementation (7.0%) - ⭐⭐
Key Exam Topics Covered:
  - Test-driven development for LLMs and RAG
  - LLM-based synthetic data generation
  - Prompt engineering for data steering (3-5 example pattern)
  - Domain-specific query generation
  - NVIDIA Nemotron-4-340B for synthetic data
  - Quality validation and filtering strategies
  - Synthesizer mixing and customization

## MODULE 5: RAG Evaluation Metrics and Frameworks
Primary Exam Domains:
  ⭐⭐⭐ Evaluation and Tuning (13.0%) - ⭐⭐⭐
Secondary Exam Domains:
  ⭐⭐ Agent Development (15.0%) - ⭐⭐
Key Exam Topics Covered:
  - LLM-as-a-Judge methodology and limitations
  - Ragas framework architecture and metrics
  - Generation metrics (Faithfulness, Answer Relevancy, Context Utilization)
  - Retrieval metrics (Context Precision, Context Recall, Context Relevance)
  - Custom metric development from scratch
  - Metric interpretation and actionable insights
  - Multi-stage evaluation pipelines

## MODULE 6: Semantic Search System Evaluation
Primary Exam Domains:
  ⭐⭐⭐ Evaluation and Tuning (13.0%) - ⭐⭐⭐
  ⭐⭐⭐ Knowledge Integration and Data Handling (10.0%) - ⭐⭐⭐
Key Exam Topics Covered:
  - Legacy BM25 system evaluation with modern techniques
  - Applying Ragas to non-RAG search systems
  - Hybrid evaluation strategies (RAG + Semantic Search)
  - Ranking algorithm assessment and optimization
  - Enterprise system integration considerations

## MODULE 7: Production Deployment and Advanced Topics
Primary Exam Domains:
  ⭐ Deployment and Scaling (13.0%) - ⭐
  ⭐ Run, Monitor, and Maintain (5.0%) - ⭐
Secondary Exam Domains:
  ⭐ Safety, Ethics, and Compliance (5.0%) - ⭐
  ⭐ Human-AI Interaction and Oversight (5.0%) - ⭐
Key Exam Topics Covered:
  - Temporal data handling and time-weighted retrieval
  - Regulatory compliance (GDPR, HIPAA)
  - Continuous evaluation in production
  - Performance profiling and cost-efficiency trade-offs
  - A/B testing frameworks for RAG systems
  - Monitoring, observability, and feedback loops
  - Multi-language and low-resource language challenges

## STUDY RECOMMENDATIONS

1. PRIMARY FOCUS AREAS (⭐⭐⭐)
   - Modules 4, 5, 6: Evaluation and Tuning (13% of exam)
   - Deep dive into Ragas, LLM-as-a-Judge, custom metrics
   - Practice synthetic data generation and prompt engineering

2. CORE CONTENT AREAS (⭐⭐⭐)
   - Modules 2, 3: Knowledge Integration and Agent Development
   - Master embeddings, vector stores, RAG architecture
   - Practice component-level debugging

3. SUPPORTING CONTENT (⭐⭐)
   - Module 1: Agent Architecture foundations
   - Module 7: Production deployment context
   - Understand NVIDIA platform integration throughout

4. ADDITIONAL PREPARATION
   - Complete all hands-on notebooks and debugging exercises
   - Take mock certification exam (60-70 questions)
   - Review one-page concept summaries for each module
   - Study recommended reading materials
   - Consider additional NVIDIA courses for comprehensive coverage

## EXAM SUCCESS TIPS
- Focus on practical application, not just theory
- Understand component interactions in RAG pipelines
- Master metric selection and interpretation
- Know NVIDIA tools: NIM, NeMo, Triton, Nemotron
- Practice debugging retrieval vs generation failures
- Understand enterprise considerations (compliance, scaling)
- Review RAG evaluation in context of agentic AI systems


## Exam domains

### Evaluation tuning

#### Name

Evaluation and Tuning

#### Weight percentage

13.0

#### Topics covered

- Measuring agent performance
- Comparing agents across tasks and datasets
- Optimizing agent behavior
- Metric selection and interpretation
- LLM-as-a-Judge methodologies
- Custom metric development
- Performance benchmarking

#### Coverage level

⭐⭐⭐

### Knowledge integration

#### Name

Knowledge Integration and Data Handling

#### Weight percentage

10.0

#### Topics covered

- External knowledge integration
- Diverse data type management
- Vector stores and embeddings
- Data preprocessing and augmentation
- Retrieval pipeline implementation
- Chunking strategies
- Domain-specific data handling

#### Coverage level

⭐⭐⭐

### Agent development

#### Name

Agent Development

#### Weight percentage

15.0

#### Topics covered

- Building and integrating agents
- Agent enhancement techniques
- RAG pipeline implementation
- Component-level debugging
- Synthetic data generation
- Test-driven development for agents

#### Coverage level

⭐⭐

### Agent architecture

#### Name

Agent Architecture and Design

#### Weight percentage

15.0

#### Topics covered

- Foundational agent structuring
- Agent interaction patterns
- Reasoning and communication design
- Search system evolution
- RAG architecture patterns
- Hybrid system design

#### Coverage level

⭐⭐

### Deployment scaling

#### Name

Deployment and Scaling

#### Weight percentage

13.0

#### Topics covered

- Operationalizing agentic systems
- Scaling strategies
- Production deployment
- Performance optimization
- Cost-efficiency trade-offs

#### Coverage level

⭐

### Run monitor maintain

#### Name

Run, Monitor, and Maintain

#### Weight percentage

5.0

#### Topics covered

- Ongoing operation
- System monitoring
- Maintenance procedures
- Continuous evaluation
- Feedback loops

#### Coverage level

⭐

### Nvidia platform

#### Name

NVIDIA Platform Implementation

#### Weight percentage

7.0

#### Topics covered

- NVIDIA NIM for embeddings and inference
- NVIDIA Nemotron for synthetic data
- NVIDIA Triton for deployment
- NVIDIA NeMo for agent development
- NVIDIA Agent Intelligence Toolkit

#### Coverage level

⭐⭐

### Cognition planning memory

#### Name

Cognition, Planning, and Memory

#### Weight percentage

10.0

#### Topics covered

- Reasoning strategies
- Decision-making processes
- Memory management
- Multi-step reasoning
- Orchestration patterns

#### Coverage level

⭐

### Safety ethics compliance

#### Name

Safety, Ethics, and Compliance

#### Weight percentage

5.0

#### Topics covered

- Responsible AI principles
- Ethical standards
- Legal compliance (GDPR, HIPAA)
- Regulatory frameworks
- Data privacy and security

#### Coverage level

⭐

### Human ai interaction

#### Name

Human-AI Interaction and Oversight

#### Weight percentage

5.0

#### Topics covered

- Human oversight design
- Effective interaction patterns
- User feedback collection
- Human-in-the-loop systems

#### Coverage level

⭐

## Module mappings

### Module number

1

### Module title

Evolution of Search to RAG Systems

### Primary domains

#### Name

Agent Architecture and Design

#### Weight percentage

15.0

#### Topics covered

- Foundational agent structuring
- Agent interaction patterns
- Reasoning and communication design
- Search system evolution
- RAG architecture patterns
- Hybrid system design

#### Coverage level

⭐⭐

### Secondary domains

#### Name

Knowledge Integration and Data Handling

#### Weight percentage

10.0

#### Topics covered

- External knowledge integration
- Diverse data type management
- Vector stores and embeddings
- Data preprocessing and augmentation
- Retrieval pipeline implementation
- Chunking strategies
- Domain-specific data handling

#### Coverage level

⭐⭐⭐

### Key exam topics

- Classic search architecture (crawling, indexing, ranking)
- BM25 vs semantic search comparison
- Hybrid system design (BM25 + Vector + Re-ranking)
- Search approach selection frameworks
- RAG architecture foundations

### Module number

2

### Module title

Embeddings and Vector Stores

### Primary domains

#### Name

Knowledge Integration and Data Handling

#### Weight percentage

10.0

#### Topics covered

- External knowledge integration
- Diverse data type management
- Vector stores and embeddings
- Data preprocessing and augmentation
- Retrieval pipeline implementation
- Chunking strategies
- Domain-specific data handling

#### Coverage level

⭐⭐⭐

### Secondary domains

#### Name

NVIDIA Platform Implementation

#### Weight percentage

7.0

#### Topics covered

- NVIDIA NIM for embeddings and inference
- NVIDIA Nemotron for synthetic data
- NVIDIA Triton for deployment
- NVIDIA NeMo for agent development
- NVIDIA Agent Intelligence Toolkit

#### Coverage level

⭐⭐

### Key exam topics

- Multi-dimensional similarity and embedding fundamentals
- Domain-specific embedding models (code, finance, healthcare, multilingual)
- NVIDIA NIM embedding models (NV-Embed-v2)
- Vector store configuration and optimization
- Chunking strategies for different data types
- Tabular data transformation for embeddings

### Module number

3

### Module title

RAG Architecture and Component Analysis

### Primary domains

#### Name

Agent Architecture and Design

#### Weight percentage

15.0

#### Topics covered

- Foundational agent structuring
- Agent interaction patterns
- Reasoning and communication design
- Search system evolution
- RAG architecture patterns
- Hybrid system design

#### Coverage level

⭐⭐

#### Name

Agent Development

#### Weight percentage

15.0

#### Topics covered

- Building and integrating agents
- Agent enhancement techniques
- RAG pipeline implementation
- Component-level debugging
- Synthetic data generation
- Test-driven development for agents

#### Coverage level

⭐⭐

### Secondary domains

#### Name

Cognition, Planning, and Memory

#### Weight percentage

10.0

#### Topics covered

- Reasoning strategies
- Decision-making processes
- Memory management
- Multi-step reasoning
- Orchestration patterns

#### Coverage level

⭐

### Key exam topics

- Three-stage RAG pipeline (Retrieval → Augmentation → Generation)
- Component-level failure diagnosis
- Retrieval vs generation failure differentiation
- Context relevance assessment
- Response accuracy and faithfulness evaluation
- Orchestration patterns and multi-step reasoning

### Module number

4

### Module title

Synthetic Test Data Generation

### Primary domains

#### Name

Evaluation and Tuning

#### Weight percentage

13.0

#### Topics covered

- Measuring agent performance
- Comparing agents across tasks and datasets
- Optimizing agent behavior
- Metric selection and interpretation
- LLM-as-a-Judge methodologies
- Custom metric development
- Performance benchmarking

#### Coverage level

⭐⭐⭐

#### Name

Agent Development

#### Weight percentage

15.0

#### Topics covered

- Building and integrating agents
- Agent enhancement techniques
- RAG pipeline implementation
- Component-level debugging
- Synthetic data generation
- Test-driven development for agents

#### Coverage level

⭐⭐

### Secondary domains

#### Name

NVIDIA Platform Implementation

#### Weight percentage

7.0

#### Topics covered

- NVIDIA NIM for embeddings and inference
- NVIDIA Nemotron for synthetic data
- NVIDIA Triton for deployment
- NVIDIA NeMo for agent development
- NVIDIA Agent Intelligence Toolkit

#### Coverage level

⭐⭐

### Key exam topics

- Test-driven development for LLMs and RAG
- LLM-based synthetic data generation
- Prompt engineering for data steering (3-5 example pattern)
- Domain-specific query generation
- NVIDIA Nemotron-4-340B for synthetic data
- Quality validation and filtering strategies
- Synthesizer mixing and customization

### Module number

5

### Module title

RAG Evaluation Metrics and Frameworks

### Primary domains

#### Name

Evaluation and Tuning

#### Weight percentage

13.0

#### Topics covered

- Measuring agent performance
- Comparing agents across tasks and datasets
- Optimizing agent behavior
- Metric selection and interpretation
- LLM-as-a-Judge methodologies
- Custom metric development
- Performance benchmarking

#### Coverage level

⭐⭐⭐

### Secondary domains

#### Name

Agent Development

#### Weight percentage

15.0

#### Topics covered

- Building and integrating agents
- Agent enhancement techniques
- RAG pipeline implementation
- Component-level debugging
- Synthetic data generation
- Test-driven development for agents

#### Coverage level

⭐⭐

### Key exam topics

- LLM-as-a-Judge methodology and limitations
- Ragas framework architecture and metrics
- Generation metrics (Faithfulness, Answer Relevancy, Context Utilization)
- Retrieval metrics (Context Precision, Context Recall, Context Relevance)
- Custom metric development from scratch
- Metric interpretation and actionable insights
- Multi-stage evaluation pipelines

### Module number

6

### Module title

Semantic Search System Evaluation

### Primary domains

#### Name

Evaluation and Tuning

#### Weight percentage

13.0

#### Topics covered

- Measuring agent performance
- Comparing agents across tasks and datasets
- Optimizing agent behavior
- Metric selection and interpretation
- LLM-as-a-Judge methodologies
- Custom metric development
- Performance benchmarking

#### Coverage level

⭐⭐⭐

#### Name

Knowledge Integration and Data Handling

#### Weight percentage

10.0

#### Topics covered

- External knowledge integration
- Diverse data type management
- Vector stores and embeddings
- Data preprocessing and augmentation
- Retrieval pipeline implementation
- Chunking strategies
- Domain-specific data handling

#### Coverage level

⭐⭐⭐

### Key exam topics

- Legacy BM25 system evaluation with modern techniques
- Applying Ragas to non-RAG search systems
- Hybrid evaluation strategies (RAG + Semantic Search)
- Ranking algorithm assessment and optimization
- Enterprise system integration considerations

### Module number

7

### Module title

Production Deployment and Advanced Topics

### Primary domains

#### Name

Deployment and Scaling

#### Weight percentage

13.0

#### Topics covered

- Operationalizing agentic systems
- Scaling strategies
- Production deployment
- Performance optimization
- Cost-efficiency trade-offs

#### Coverage level

⭐

#### Name

Run, Monitor, and Maintain

#### Weight percentage

5.0

#### Topics covered

- Ongoing operation
- System monitoring
- Maintenance procedures
- Continuous evaluation
- Feedback loops

#### Coverage level

⭐

### Secondary domains

#### Name

Safety, Ethics, and Compliance

#### Weight percentage

5.0

#### Topics covered

- Responsible AI principles
- Ethical standards
- Legal compliance (GDPR, HIPAA)
- Regulatory frameworks
- Data privacy and security

#### Coverage level

⭐

#### Name

Human-AI Interaction and Oversight

#### Weight percentage

5.0

#### Topics covered

- Human oversight design
- Effective interaction patterns
- User feedback collection
- Human-in-the-loop systems

#### Coverage level

⭐

### Key exam topics

- Temporal data handling and time-weighted retrieval
- Regulatory compliance (GDPR, HIPAA)
- Continuous evaluation in production
- Performance profiling and cost-efficiency trade-offs
- A/B testing frameworks for RAG systems
- Monitoring, observability, and feedback loops
- Multi-language and low-resource language challenges
