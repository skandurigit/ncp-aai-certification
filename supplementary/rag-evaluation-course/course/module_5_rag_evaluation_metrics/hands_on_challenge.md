============================================================================
    HANDS-ON CHALLENGE: CUSTOM METRIC FOR CODE GENERATION
    ============================================================================
    
    SCENARIO:
    You're building a RAG system that generates code snippets for developers.
    Standard metrics don't capture code-specific quality aspects like:
    - Syntax correctness
    - Best practices adherence
    - Error handling
    - Code efficiency
    - Documentation quality
    
    YOUR TASK:
    Create a custom "Code Quality Score" metric that evaluates these aspects.
    
    STEP 1: DESIGN EVALUATION CRITERIA (30 minutes)
    -----------------------------------------------
    Define 4-6 specific criteria for evaluating code quality.
    
    Example criteria to consider:
    - Syntax Correctness: Is the code syntactically valid?
    - Functionality: Does it solve the stated problem?
    - Best Practices: Does it follow language conventions?
    - Error Handling: Does it handle edge cases?
    - Efficiency: Is the algorithm/approach efficient?
    - Readability: Is the code clear and well-structured?
    - Documentation: Are there helpful comments?
    
    For each criterion:
    - Define what "good" looks like
    - Define what "bad" looks like
    - Assign a weight or score range
    
    STEP 2: CREATE PROMPT TEMPLATE (30 minutes)
    -------------------------------------------
    Write a detailed prompt for the LLM judge that:
    - Explains the evaluation task clearly
    - Lists all evaluation criteria
    - Provides scoring guidance (0-1 scale)
    - Includes placeholders for {question}, {response}, {context}
    - Specifies output format (JSON with score and reasoning)
    
    Best practices:
    - Be extremely specific (as if explaining to a child)
    - Include 1-2 examples of good vs bad code
    - Break down scoring (e.g., 0.25 per criterion)
    - Request structured output for parsing
    
    STEP 3: IMPLEMENT METRIC DEFINITION (20 minutes)
    ------------------------------------------------
    Create a MetricDefinition object with:
    - name: "Code Quality Score"
    - description: Clear explanation of what it measures
    - evaluation_criteria: List of your criteria
    - prompt_template: Your detailed prompt
    - scoring_method: "llm"
    
    Example:
    ```python
    code_quality_def = MetricDefinition(
        name="Code Quality Score",
        description="Evaluates generated code on syntax, functionality, and best practices",
        evaluation_criteria=[
            "Syntax correctness",
            "Functional correctness",
            "Best practices adherence",
            "Error handling"
        ],
        prompt_template='''
        Evaluate the quality of this generated code...
        [Your detailed prompt here]
        ''',
        scoring_method="llm"
    )
    ```
    
    STEP 4: TEST YOUR METRIC (30 minutes)
    -------------------------------------
    1. Create your custom metric using EvaluationFramework
    2. Run it on the provided sample data (3 code examples)
    3. Analyze the scores - do they make sense?
    4. Identify which code sample scored highest/lowest
    5. Verify the reasoning aligns with your criteria
    
    Example:
    ```python
    framework = EvaluationFramework(llm_endpoint="nvidia/llama-3-70b")
    code_metric = framework.create_custom_metric(code_quality_def)
    
    # Test on samples
    test_set = TestSet(
        questions=[...],
        contexts=[...],
        responses=[...]
    )
    
    results = framework.evaluate_rag(test_set, metrics=["code_quality_score"])
    ```
    
    STEP 5: ANALYZE AND REPORT (20 minutes)
    ---------------------------------------
    Write a brief analysis report including:
    
    1. Metric Design Rationale
       - Why you chose these specific criteria
       - How they address code generation quality
    
    2. Test Results
       - Scores for each sample
       - Which sample scored highest/lowest and why
       - Whether scores align with your expectations
    
    3. Insights and Recommendations
       - What the metric reveals about code quality
       - How to use this metric for optimization
       - Potential improvements to the metric
    
    DELIVERABLES:
    -------------
    1. metric_definition.py - Your MetricDefinition code
    2. test_results.json - Evaluation results on sample data
    3. analysis_report.md - Your analysis and insights
    
    EVALUATION RUBRIC:
    ------------------
    - Metric Design (30 pts): Comprehensive, clear, appropriate criteria
    - Prompt Engineering (30 pts): Well-structured, clear, includes examples
    - Implementation (20 pts): Correct structure, proper integration
    - Testing & Analysis (20 pts): Thorough testing, meaningful insights
    
    BONUS CHALLENGES:
    -----------------
    1. Create a second metric for "Code Security Score"
    2. Implement multi-language support (Python, JavaScript, Java)
    3. Add automated syntax checking before LLM evaluation
    4. Create a composite metric combining multiple sub-metrics
    
    TIPS FOR SUCCESS:
    -----------------
    - Start simple, then refine based on test results
    - Use the 3-5 example pattern in your prompt
    - Test on edge cases (syntax errors, incomplete code)
    - Compare your metric with human judgment
    - Iterate on prompt based on LLM judge outputs
    
    TIME ESTIMATE: 2-2.5 hours
    
    Good luck! 🚀

[Interactive challenge notebook](hands_on_challenge.ipynb)
