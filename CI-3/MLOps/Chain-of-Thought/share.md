# Overall Plan

## Group 22 - Chain-of-Thought at Inference

1. Chain-of-Thought Foundations
2. Direct Prompting, Zero-Shot CoT, and Few-Shot CoT
3. Intermediate Reasoning Steps and Failure Modes
4. Research Findings and Benchmark Results
5. Self-Consistency and Inference-Time Computation
6. Demo Different Prompting Methods
7. Trade-offs: Accuracy, Latency, and Cost

## Group 09 - Reasoning Model Training and Output Verification

1. Supervised Fine-Tuning for Reasoning
2. Reinforcement Learning with Rewards for Correct Answers
3. Reasoning Model Training Case Study
4. Tool-Based Output Verification Demo
5. Diagnosing and Correcting Reasoning Errors
6. Evaluation of Answer Accuracy, Step Validity, and Faithfulness

# Group 22 Presentation Plan

**Rabyâ RAGHIB and Othmane Chiguer**

## I. Chain-of-Thought Foundations

- Why Chain-of-Thought (CoT)
- CoT definition and an example

## II. Direct Prompting, Zero-Shot CoT, and Few-Shot CoT

- Direct prompts for final answers
- Zero-shot instructions for intermediate steps
- Few-shot examples with reasoning steps

## III. Intermediate Reasoning Steps and Failure Modes

- Scratchpad mechanism and partial results
- Error propagation across steps
- Faithfulness of generated explanations

## IV. Research Findings and Benchmark Results

- Published results
- Final-answer accuracy and comparisons across models and prompts

## V. Self-Consistency and Inference-Time Computation

- Multiple solution samples from the same model
- Final-answer voting and repeated errors

## VI. Demo Different Prompting Methods

- Side-by-side comparison on the same model and problems
- Answer scoring, format checks, and sample errors

## VII. Trade-offs: Accuracy, Latency, and Cost

- Accuracy, latency, and token use by prompting method
- Accuracy gains and serving costs of extra solution attempts
