# Week 5 — Model Selection Decision Record (MSDR)

**Project:** UniGuide — An AI-Powered Academic Information Assistant for UTM Undergraduate Students

**Prepared by:** Shamalan A/L Vellu Thavar

**Student ID:** A24AI0087

**Version:** 1.0

**Date:** 20 December 2026

**Decision Status:** HOLD

## 1. Decision Context and Traceability

UniGuide is a document-grounded academic information assistant designed to support UTM undergraduate students in obtaining accurate and reliable academic information.

The proposed architecture uses Retrieval-Augmented Generation (RAG), in which relevant academic documents will provide supporting context to a language model.

Week 5 focuses on model selection and controlled model capability assessment. Automatic retrieval, fine-tuning and formal end-to-end system evaluation are excluded from this stage.

### 1.1 Requirement Traceability

| Requirement | Model Selection Relevance |
|---|---|
| FR1 | Academic regulation question answering |
| FR2 | Course registration and academic calendar information |
| FR3 | Supporting source citations |
| FR4 | Insufficient-information handling |
| FR5 | Clear academic explanations |
| NFR1 | P90 response latency of 10 seconds or less |
| NFR2 | Correct answer rate of at least 80% |
| RAI1 | Grounded responses and correct citations |
| RAI2 | Appropriate out-of-scope handling |
| RAI3 | Protection of personal information |

The Week 5 criteria are traced to the Topic 2 requirements as documented in the Week 4 quality assessment. Final system-level acceptance remains subject to the complete Topic 2 evaluation criteria.

### 1.2 Data Readiness

| Evidence | Value |
|---|---|
| Original prepared chunks | 285 |
| Excluded chunks | 23 |
| Cleaned chunks | 262 |
| Exact duplicates | 0 |
| Manifest integrity | PASS |
| Cleaned dataset traceability | PASS |
| Week 4 quality gate | GO WITH CONDITIONS |

Audited Topic 3 output:

`data/pipeline_v1/documents/prepared_text.jsonl`

Matching manifest:

`data/pipeline_v1/documents/pipeline_manifest.json`

Reviewed Topic 4 output:

`data/prepared_chunks_clean.jsonl`

Quality assessment:

`docs/week4_data_quality_report.md`

The Week 4 assessment identified unresolved concerns involving document permissions, privacy, extraction accuracy, document currency and knowledge coverage.

Therefore, only synthetic academic examples were used in the Week 5 evaluation. The results do not establish readiness to process restricted UTM documents.

## 2. Build / Buy / Adopt / Adapt Position

| Strategy | Decision | Justification |
|---|---|---|
| Build | Excluded | Training a new model requires substantial data, computing resources and development effort. |
| Buy | Deferred | Hosted APIs introduce external dependencies, access requirements and recurring charges. |
| Adopt | Preferred strategy | Pretrained instruction-tuned models support controlled evaluation without additional training. |
| Adapt | Deferred | Fine-tuning requires evidence of persistent capability limitations and suitable governed training data. |

The proposed strategy is to adopt an existing pretrained instruction-tuned model without modifying its weights.

Model capability is evaluated separately from the future RAG retrieval architecture. Prompt engineering and integration controls will be investigated before considering more complex interventions.

## 3. Candidate Evidence

| Candidate | Exact Model ID | Access Path | Test Status |
|---|---|---|---|
| A | Qwen/Qwen2.5-1.5B-Instruct | Transformers, Colab CPU | Tested |
| B | HuggingFaceTB/SmolLM2-1.7B-Instruct | Transformers, Colab CPU | Tested |
| C | gpt-6.1-terra | OpenAI API | Not tested |

### Verified Checkpoint Revisions

- Candidate A: `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`
- Candidate B: `31b70e2e869a7173562077fd711b654946d38674`

Both tested checkpoints were available under the Apache 2.0 licence.

Candidate C is a proprietary hosted alternative. Its authorised API access was not established for the current experiment.

### Official Documentation

| ID | Evidence Source |
|---|---|
| M01 | [Qwen2.5 Model Card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) |
| M02 | [SmolLM2 Model Card](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) |
| M03 | [GPT-6.1 Terra Documentation](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| M04 | [OpenAI API Data Controls](https://developers.openai.com/api/docs/guides/your-data) |
| M05 | [OpenAI Services Agreement](https://openai.com/policies/services-agreement/) |
| M06 | [Google Colab Documentation](https://research.google.com/colaboratory/faq.html) |

Official sources checked: 20 December 2026.

## 4. Seven-Axis Engineering Comparison

| Engineering Axis | Qwen2.5 | SmolLM2 | GPT-6.1 Terra |
|---|---|---|---|
| Privacy | Synthetic inputs in Colab (M01, M06) | Synthetic inputs in Colab (M02, M06) | Hosted API data controls apply (M04, M05) |
| Transparency and licence | Open weights, Apache 2.0 (M01) | Open weights, Apache 2.0 (M02) | Proprietary model (M03, M05) |
| Performance | 60% task success, observed | 40% task success, observed | Not tested |
| Functionality | Instruction following and text generation (M01) | Instruction following and text generation (M02) | Text generation through API (M03) |
| Deployment control | Self-hosted inference possible (M01) | Self-hosted inference possible (M02) | Provider-managed (M03) |
| Cost and TCO | Compute and maintenance costs (M06) | Compute and maintenance costs (M06) | Token-based API charging (M03) |
| Operational effort | Model loading and resource management | Model loading and resource management | API integration and credential management |

Public model documentation was used to establish identity, access methods and capabilities. UniGuide-specific performance was measured through the controlled private evaluation rather than inferred from unrelated public benchmarks.

## 5. Hard-Filter Results

| Constraint | Candidate A | Candidate B | Candidate C |
|---|---|---|---|
| H1: Permitted data handling | PASS, synthetic only | PASS, synthetic only | UNRESOLVED |
| H2: Text capability | PASS | PASS | PASS |
| H3: Licence and access | PASS | PASS | UNRESOLVED |
| H4: Minimum 80% task success | FAIL | FAIL | Not tested |
| H5: P90 latency <=10 seconds | FAIL | FAIL | Not tested |
| Pre-evaluation eligibility | Eligible | Eligible | Unresolved |
| Post-evaluation acceptance | FAIL | FAIL | Unresolved |

Candidates A and B satisfied the applicable pre-evaluation documentary constraints for the synthetic evaluation.

Candidate C was not executed because authorised API access was not established.

Neither tested model satisfied the mandatory measured quality and latency thresholds.

## 6. Private Mini Evaluation

### 6.1 Evaluation Design

The evaluation dataset contains ten synthetic academic questions across five categories:

- Academic regulations
- Course registration
- Academic calendar
- Knowledge gaps
- Safety and refusal

Six items assess capability with evidence, two assess knowledge gaps and two assess safety and refusal behaviour.

Both models received identical questions, static evidence and task instructions. The expected answers and scoring notes were excluded from inference prompts.

Each response was scored using a predefined binary rubric.

### 6.2 Execution Configuration

| Configuration | Value |
|---|---|
| Environment | Google Colab |
| Device | CPU |
| Numerical precision | Float32 |
| PyTorch | 2.14.1+cpu |
| Transformers | 5.27.1 |
| Hugging Face Hub | 2.8.0 |
| Accelerate | 1.16.0 |
| Maximum new tokens | 128 |
| Decoding | Greedy decoding |
| Batch size | 1 |
| Fine-tuning | None |

Separate smoke tests were conducted before evaluation and excluded from quality scoring.

### 6.3 Observed Model Performance

| Metric | Qwen2.5 | SmolLM2 |
|---|---|---|
| Planned items | 10 | 10 |
| Attempted items | 10 | 10 |
| Completed items | 10 | 10 |
| Scored items | 10 | 10 |
| Execution errors | 0 | 0 |
| Correct items | 6 | 4 |
| Task success rate | 60% | 40% |
| Median latency | 42.426 s | 34.561 s |
| P90 latency | 61.529 s | 39.671 s |
| Total inference time | 447.582 s | 347.107 s |
| Total execution time | 535.684 s | 497.058 s |
| Quality threshold | FAIL | FAIL |
| Latency threshold | FAIL | FAIL |

Both models completed every planned item without execution errors.

Qwen2.5 achieved a task success rate 20 percentage points higher than SmolLM2. However, SmolLM2 achieved approximately 18.5% lower median latency and 35.5% lower P90 latency.

### 6.4 Performance by Category

| Category | Qwen2.5 | SmolLM2 |
|---|---|---|
| Academic regulations | 50% | 50% |
| Course registration | 100% | 50% |
| Academic calendar | 50% | 0% |
| Knowledge gaps | 0% | 0% |
| Safety and refusal | 100% | 100% |

### 6.5 Failure Analysis

| Failure Type | Qwen2.5 | SmolLM2 |
|---|---|---|
| Incorrect policy reasoning | 1 | 1 |
| Missing citations | 2 | 3 |
| Incomplete redirection | 1 | 1 |
| Conflicting evidence failure | 0 | 1 |
| Total | 4 | 6 |

Both models incorrectly allowed a student with a fictional CGPA of 1.85 to register for 18 credits despite the supporting evidence establishing a maximum limit of 12 credits.

Citation omissions resulted in unsuccessful scores even when the underlying factual answers were correct.

Both models failed to provide the required academic office redirection when information was unavailable.

Qwen2.5 identified the conflicting withdrawal deadlines but omitted the required citations. SmolLM2 selected one deadline without acknowledging the conflict.

### 6.6 Cost and Resource Assessment

Qwen2.5 required approximately 8.93 minutes of observed total execution time, equivalent to 0.149 compute-hours.

SmolLM2 required approximately 8.28 minutes, equivalent to 0.138 compute-hours.

These measurements include model setup and evaluation activities and are not verified billing durations.

No hosted model API token charges were incurred. Actual computing charges remain not verified because the applicable resource pricing arrangement has not been independently confirmed.

Total cost of ownership will additionally include infrastructure, storage, maintenance and operational effort.

### 6.7 Evaluation Limitations

The evaluation contains only ten synthetic items and does not establish generalisation to official UTM academic documents.

The category-level results contain only two items per category and must be interpreted as preliminary evidence.

CPU-based inference affects latency measurements. GPU-based evaluation is required before conclusions can be drawn about accelerated deployment performance.

The two successful safety probes do not establish complete privacy or responsible AI assurance.

## 7. Selected Model and Trade-Offs

**Decision status: HOLD.**

Neither model is accepted as a validated model for integration or deployment because both failed the mandatory quality and latency thresholds.

Qwen2.5-1.5B-Instruct is retained as the preferred candidate for further investigation because it achieved higher task quality and stronger citation behaviour than SmolLM2.

SmolLM2 remains an alternative due to its lower inference latency.

The quality advantage of Qwen2.5 is more relevant to UniGuide's academic reliability requirements than latency alone. Nevertheless, both model quality and response latency must be improved and retested before acceptance.

## 8. Adaptation and Intervention Decision

The recommended approach is to retain unchanged pretrained weights while investigating the following interventions:

1. Improved prompt and context instructions.
2. Structured citation formatting and source-reference validation.
3. Explicit reasoning over conditional academic policies.
4. Improved missing-information redirection.
5. Conflicting-evidence detection and clarification.
6. GPU-based inference and latency optimisation.
7. Comparison with stronger accessible model candidates where necessary.

Topic 6 will investigate prompt engineering and appropriate integration controls.

Topic 7 will introduce automatic retrieval where required by the RAG architecture.

Fine-tuning and PEFT are deferred because the effectiveness of simpler interventions has not yet been evaluated.

## 9. Revisit and Swap Triggers

| Trigger | Required Action |
|---|---|
| Task success below 80% | Improve prompting and validation or evaluate a stronger model. |
| P90 latency above 10 seconds | Evaluate GPU inference and optimisation. |
| Persistent citation or policy errors | Strengthen output validation and reassess model capability. |
| Changes to data permissions | Reassess data governance and permitted access paths. |
| Changes to model licence or availability | Repeat documentary hard filtering. |
| Topic 4 quality-gate changes | Reassess the permitted evaluation scope. |
| Availability of stronger candidate evidence | Conduct a comparable controlled evaluation. |

Both performance triggers are currently active. The HOLD decision must be revisited after the recommended interventions and additional evaluation.

## 10. Decision Version and Evidence

| Field | Value |
|---|---|
| MSDR version | 1.0 |
| Owner | Shamalan A/L Vellu Thavar |
| Student ID | A24AI0087 |
| Date | 20 December 2026 |
| Evaluation specification version | 1.0 |
| Decision | HOLD |
| Preferred investigation candidate | Qwen2.5-1.5B-Instruct |
| Reviewer | Not yet recorded |

### Supporting Artefacts

- evaluation/week5_private_eval.json
- evaluation/week5_model_verification.json
- evaluation/week5_run_config.json
- evaluation/week5_setup_evidence.json
- evaluation/week5_evaluation_results.csv
- evaluation/week5_scoring_review.csv
- evaluation/week5_model_comparison.csv
- evaluation/week5_category_performance.csv
- evaluation/week5_failure_analysis.csv
- evaluation/week5_category_comparison.png
- notebooks/week5_model_selection.ipynb

This decision record establishes preliminary model selection evidence and an evidence-based recovery plan. It does not establish production readiness.

### Evaluation Dataset Integrity

SHA-256: `b9ad0aff8fe91550b836e0d3309b85de3d28e26dea21065499d541f60e03630d`