# Module 02: Agent Development Key Concepts

## Exam Weight: 15%

## Summary
Build production-ready agents by engineering prompts, integrating tools and multimodal models, handling failures, streaming responses, and refining decision-making.

## Core Topics
- Prompt Engineering
- Tool Integration
- Error Handling
- Conversation Flows
- Evaluation and Refinement

## Must-Know Takeaways
1. Prompts should be clear, structured, and dynamically chained for complex tasks
2. Tools need clear schemas, input validation, and robust error handling
3. Retry transient failures with exponential backoff and use circuit breakers for cascading failures
4. Stream responses to create responsive conversational experiences
5. Evaluate and refine prompts and decision strategies iteratively
6. Use NVIDIA NIM for production inference and NeMo Guardrails for safety

## NVIDIA Relevance
NVIDIA NIM provides OpenAI-compatible inference endpoints, while NeMo Guardrails adds programmable safety around tool-using agents.

## Study Checklist
- [ ] Read every file in `concepts/`
- [ ] Work through the notebooks in `notebooks/`
- [ ] Complete the lab in `labs/` and run its tests
- [ ] Score at least 85% on `mock-questions/full-practice-exam.md`
