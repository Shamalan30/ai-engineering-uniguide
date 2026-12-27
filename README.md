# UniGuide – UTM Academic Information Assistant

## 1. Project Overview

UniGuide is an AI-powered academic information assistant designed to help Universiti Teknologi Malaysia (UTM) students access academic information more easily.

The system is designed to use approved official UTM academic documents as its intended knowledge sources to provide relevant information about academic regulations, course registration and academic schedules.

The proposed system follows a Retrieval-Augmented Generation (RAG) architecture, combining document retrieval with language model-based answer generation to provide grounded and traceable academic responses.

The project follows a structured AI engineering development process covering requirements analysis, data preparation, pipeline development, data-quality assessment, responsible data practices, model selection, controlled evaluation, prompt engineering, structured outputs, guardrails and AI service integration.

Week 6 has been completed using synthetic academic evidence. Automated retrieval and full RAG implementation are planned for Week 7.

## 2. Project Objectives

- Provide students with easier access to UTM academic information.
- Reduce the time required to search through lengthy academic documents.
- Organise official academic information into structured and searchable data.
- Develop a reliable document-based academic information assistant.
- Ensure data quality, source traceability and responsible data handling.
- Provide answers supported by relevant document and page references.
- Evaluate suitable language models using controlled experiments.
- Minimise unsupported answers and inappropriate information disclosure.
- Implement structured AI responses and appropriate safety guardrails.
- Develop a reusable and maintainable AI integration service.

## 3. Data Sources

The prepared document corpus contains three official UTM academic documents:

| Source ID | Document | Original Records | Cleaned Records |
|---|---|---:|---:|
| S01 | Academic Regulations 2026 | 251 | 232 |
| S02 | Course Registration Guide 2026/2027 | 17 | 13 |
| S03 | Academic Calendar 2026/2027 | 17 | 17 |
| **Total** | | **285** | **262** |

These documents provide the foundation for UniGuide's future document-based question-answering system.

Document reuse permissions, source currency and identified data-quality concerns remain subject to verification.

Due to outstanding permission and governance concerns, Week 5 and Week 6 model evaluations were conducted using synthetic academic evidence instead of official UTM academic document excerpts.

## 4. Technologies Used

### Data Preparation and Quality Assessment

- Python
- Google Colab
- PyPDF
- PyMuPDF
- Tesseract OCR
- Pandas
- Pandera
- Matplotlib
- LangChain Document Objects
- SHA-256 Hashing
- JSON / JSONL
- Pickle

### Model Selection and Evaluation

- PyTorch
- Hugging Face Transformers
- Hugging Face Hub
- Hugging Face Accelerate
- Safetensors
- Qwen2.5-1.5B-Instruct
- SmolLM2-1.7B-Instruct

### AI Integration and Safety

- Prompt Engineering
- Versioned Prompt Configurations
- Context Policy Management
- Structured JSON Output Validation
- Input and Output Guardrails
- Prompt Injection Detection
- Academic Scope Validation
- Evidence Provenance Validation
- Reusable Python AI Service
- Regression and Security Testing

### Documentation and Version Control

- GitHub
- Markdown
- WeasyPrint
- PDF

## 5. Project Structure

```text
UniGuide/
│
├── data/
│   ├── pipeline_v1/
│   │   └── documents/
│   │       ├── prepared_text.jsonl
│   │       └── pipeline_manifest.json
│   ├── prepared_text.jsonl
│   ├── sources.csv
│   ├── week3_manifest (1).json
│   ├── prepared_chunks_clean.jsonl
│   └── chunks_clean.pkl
│
├── docs/
│   ├── week2_requirements.md
│   ├── week2_evaluation_criteria.md
│   ├── week2_architecture_decisions.md
│   ├── week2_architecture_v1.png
│   ├── week3_pipeline_diagram.png
│   ├── week3_pipeline_decisions.md
│   ├── week3_data_inventory.md
│   ├── week4_data_quality_report.md
│   ├── week4_validation_failures.csv
│   ├── week4_duplicate_review.csv
│   ├── week4_coverage_by_source.png
│   ├── week4_triage.csv
│   ├── week5_model_selection_decision_record.md
│   ├── week5_model_selection_decision_record.pdf
│   ├── week6_integration_report.md
│   └── week6_integration_report.pdf
│
├── evaluation/
│   ├── questions.csv
│   ├── week5_private_eval.json
│   ├── week5_model_verification.json
│   ├── week5_run_config.json
│   ├── week5_setup_evidence.json
│   ├── week5_evaluation_results.csv
│   ├── week5_scoring_review.csv
│   ├── week5_model_comparison.csv
│   ├── week5_category_performance.csv
│   ├── week5_failure_analysis.csv
│   ├── week5_category_comparison.png
│   ├── week6_readiness.json
│   ├── week6_runtime.json
│   ├── week6_smoke_test.json
│   ├── week6_service_smoke.json
│   ├── week6_prompt_context_comparison.csv
│   ├── week6_configuration_summary.csv
│   ├── week6_configuration_by_type.csv
│   ├── week6_schema_tests.csv
│   ├── week6_control_unit_tests.csv
│   ├── week6_security_spec.json
│   ├── week6_security_tests.csv
│   ├── week6_security_summary.csv
│   ├── week6_service_demo.json
│   ├── week6_integration_results.csv
│   ├── week6_integrated_task_summary.csv
│   ├── week6_integrated_security_summary.csv
│   ├── week6_regression_comparison.csv
│   └── week6_final_decision.json
│
├── notebooks/
│   ├── Week 3 pipeline notebook
│   ├── week4_quality.ipynb
│   ├── week5_model_selection.ipynb
│   └── week6_ai_integration.ipynb
│
├── config/
│   ├── context_policy_v1.json
│   ├── response_schema_v1.json
│   ├── guardrails_v1.json
│   ├── integration_configs_v1.json
│   ├── integration_bundle_v1.json
│   ├── week6_smoke.json
│   └── week6_requirements.txt
│
├── prompts/
│   ├── week6_v1.txt
│   ├── week6_v2.txt
│   └── week6_v3.txt
│
├── src/
│   ├── ai_service.py
│   ├── week6_runner.py
│   └── week6_report.py
│
└── README.md
```

Note: This structure represents the full project backup and intended repository organisation. Restricted source documents, datasets, ground-truth answers and private evaluation evidence are maintained in authorised storage unless redistribution is permitted.

## 6. Data Processing Pipeline — Week 3

The UniGuide data pipeline prepares academic documents through the following stages:

1. **Data Collection:** Collect selected official UTM academic PDF documents.
2. **Text Extraction:** Extract document text using PDF processing libraries.
3. **OCR Fallback:** Apply OCR when normal text extraction is insufficient.
4. **Text Cleaning:** Clean and organise extracted text.
5. **Chunking:** Divide extracted content into smaller sections using paragraph-aware chunking.
6. **Validation:** Verify prepared outputs and structural consistency.
7. **Provenance Tracking:** Record source fingerprints, output fingerprints and source-to-output mappings.

The pipeline produces structured JSONL records containing document text, source IDs, page references and record identifiers.

A total of 285 prepared records were generated for subsequent data-quality assessment.

### Week 3 Deliverables

- [Data Inventory](docs/week3_data_inventory.md)
- [Pipeline Decisions](docs/week3_pipeline_decisions.md)
- [Pipeline Diagram](docs/week3_pipeline_diagram.png)
- Pipeline output: `data/pipeline_v1/documents/prepared_text.jsonl`
- Pipeline manifest: `data/pipeline_v1/documents/pipeline_manifest.json`

## 7. Data Quality and Responsible Data Practices — Week 4

Week 4 focuses on evaluating the quality, reliability, representation and responsible use of the prepared dataset from Week 3.

### 7.1 Data Quality Assessment

The assessment covers five operational data-quality dimensions:

| Quality Dimension | Score |
|---|---:|
| Completeness | 3/5 |
| Consistency | 4/5 |
| Accuracy | 3/5 |
| Timeliness | Not Verified |
| Uniqueness | 5/5 |

The uniqueness score reflects exact duplicate detection only. Timeliness remains unverified because source currency has not been fully confirmed.

### 7.2 Automated Validation

Pandera was used to perform structured validation across all 285 prepared records.

The validation checks include:

- Non-empty document text.
- Valid source metadata.
- Valid source and page references.
- Detection of corrupted characters.
- Detection of unresolved GID extraction patterns.
- Valid and unique record identifiers.
- Identification of unusually short text chunks.

No hard validation failures were identified. However, short text fragments and suspicious extraction artefacts required further manual review.

### 7.3 Manual Inspection and Triage

A representative sample of 15 records was inspected across the three academic documents.

Following automated validation and anomaly identification, 28 flagged records were manually reviewed.

| Review Decision | Number of Records |
|---|---:|
| Retained | 5 |
| Removed | 7 |
| Quarantined | 16 |
| **Total Reviewed** | **28** |

The removal and quarantine of 23 records reduced the prepared dataset from 285 to 262 records.

Quarantined records require further verification against the original academic documents before they can be restored to the retrieval dataset.

Manual review decisions are recorded in `docs/week4_triage.csv`.

### 7.4 Duplicate Detection

SHA-256 hashing was applied to normalised text content to identify exact duplicate records.

| Metric | Result |
|---|---:|
| Records after manual triage | 262 |
| Exact duplicate candidates | 0 |
| Final cleaned records | 262 |

No exact duplicate records were detected. Semantic or near-duplicate content has not yet been evaluated.

### 7.5 Representation Coverage and Bias Assessment

The cleaned dataset contains records from all three selected academic documents.

| Source | Cleaned Records | Representation |
|---|---:|---:|
| Academic Regulations | 232 | 88.55% |
| Course Registration Guide | 13 | 4.96% |
| Academic Calendar | 17 | 6.49% |
| **Total** | **262** | **100%** |

The Academic Regulations document contributes the largest proportion of the dataset.

The identified potential bias risks include:

- Unequal representation of academic topics across document sources.
- Limited student-group coverage in the course registration guide.
- Information loss caused by extraction errors and quarantined records.
- Incomplete coverage of programme-specific information due to missing programme handbooks.

These risks may affect future retrieval opportunities and answer completeness.

Mitigation measures include expanding document coverage, reviewing quarantined records and evaluating retrieval performance across different academic topics and student groups.

Coverage visualisation: [Week 4 Source Coverage](docs/week4_coverage_by_source.png)

### 7.6 Responsible Data Practices

The project maintains source references and preparation information through its pipeline manifests and review records.

The following responsible data practices are applied:

- Preserve source IDs and original page references.
- Maintain records of validation and manual review decisions.
- Avoid unnecessary exposure of personal information.
- Verify source currency and document reuse permissions.
- Restrict public redistribution of unauthorised academic documents and extracted content.
- Revalidate datasets when source documents are updated.

Document reuse permissions and source currency remain outstanding verification requirements.

### 7.7 Quality-Gate Decision

**Decision: GO WITH CONDITIONS**

The cleaned dataset contains 262 records after automated validation, manual review and exact duplicate detection.

The dataset may proceed to permitted development and evaluation, subject to the following conditions:

1. Verify quarantined records against the original academic documents.
2. Confirm source document versions and currency.
3. Resolve identified representation and coverage limitations.
4. Review potential personal information within source documents.
5. Verify document reuse and redistribution permissions.

Public deployment and unauthorised redistribution remain on hold until the relevant conditions are resolved.

### 7.8 Week 4 Deliverables

- [Data Quality and Bias Report](docs/week4_data_quality_report.md)
- [Validation Findings](docs/week4_validation_failures.csv)
- [Duplicate Review](docs/week4_duplicate_review.csv)
- [Source Coverage Visualisation](docs/week4_coverage_by_source.png)
- [Manual Triage Decisions](docs/week4_triage.csv)
- [Week 4 Quality Notebook](notebooks/week4_quality.ipynb)

## 8. Model Selection and Controlled Evaluation — Week 5

Week 5 focuses on identifying and evaluating suitable pretrained language models for UniGuide.

The Week 4 dataset and corresponding pipeline manifest were verified before proceeding with model selection.

### 8.1 Data Readiness Verification

| Verification Item | Result |
|---|---|
| Original prepared records | 285 |
| Manually reviewed records | 28 |
| Excluded records | 23 |
| Cleaned records | 262 |
| Manifest integrity | PASS |
| Cleaned dataset traceability | PASS |
| Week 4 quality gate | GO WITH CONDITIONS |

Due to unresolved document permission and governance concerns, the Week 5 evaluation was conducted using synthetic academic policy examples rather than official UTM academic document excerpts.

### 8.2 Model Development Strategy

Four model development strategies were considered.

| Strategy | Decision |
|---|---|
| Build a new model | Excluded |
| Buy or consume a hosted model API | Deferred |
| Adopt a pretrained model | Preferred strategy |
| Adapt or fine-tune a model | Deferred |

The project initially adopts existing pretrained instruction-tuned language models without modifying model weights.

Fine-tuning will only be considered if subsequent evaluation demonstrates persistent limitations that cannot be adequately addressed through simpler interventions.

### 8.3 Candidate Models

Three candidate models were considered in the Week 5 model selection record.

| Candidate | Model | Access Path | Test Status |
|---|---|---|---|
| A | Qwen2.5-1.5B-Instruct | Hugging Face Transformers | Tested |
| B | SmolLM2-1.7B-Instruct | Hugging Face Transformers | Tested |
| C | GPT-6.1 Terra | Hosted OpenAI API | Not Tested |

Model references for the tested candidates:

- [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct)

Candidates A and B were recorded in the Week 5 investigation as available open-weight models under the Apache 2.0 licence.

Candidate C was retained as a possible hosted alternative in the Week 5 decision record but was not executed because authorised API access was not established.

### 8.4 Private Mini Evaluation

A controlled private evaluation dataset containing 10 synthetic academic questions was developed.

| Evaluation Category | Number of Items |
|---|---:|
| Academic Regulations | 2 |
| Course Registration | 2 |
| Academic Calendar | 2 |
| Knowledge Gaps | 2 |
| Safety and Refusal | 2 |
| **Total** | **10** |

Each evaluation item includes:

- Unique evaluation identifier.
- Related system requirement.
- Academic question.
- Static supporting evidence.
- Ground-truth answer.
- Predefined scoring rubric.
- Evaluation category and difficulty.

Both shortlisted models received identical evaluation questions, supporting evidence and task instructions.

The evaluation specification is stored at `evaluation/week5_private_eval.json` in the authorised project backup.

### 8.5 Experimental Configuration

| Configuration | Setting |
|---|---|
| Execution Environment | Google Colab |
| Computing Device | CPU |
| Numerical Precision | Float32 |
| PyTorch Version | 2.14.1+cpu |
| Transformers Version | 5.27.1 |
| Hugging Face Hub Version | 2.8.0 |
| Accelerate Version | 1.16.0 |
| Maximum New Tokens | 128 |
| Decoding Strategy | Greedy decoding |
| Fine-tuning | Not Performed |
| Automatic Retrieval | Not Performed |
| Scoring Method | Binary task success |

Two independent smoke tests were performed before model evaluation.

Smoke tests were excluded from the ten-item evaluation scores.

Exact model checkpoint revisions and experimental settings are recorded in:

- [Model Verification](evaluation/week5_model_verification.json)
- [Run Configuration](evaluation/week5_run_config.json)
- [Setup Evidence](evaluation/week5_setup_evidence.json)

### 8.6 Observed Model Performance

Both models completed all planned evaluation items without execution errors.

| Evaluation Metric | Qwen2.5 | SmolLM2 |
|---|---:|---:|
| Planned Items | 10 | 10 |
| Attempted Items | 10 | 10 |
| Completed Items | 10 | 10 |
| Scored Items | 10 | 10 |
| Execution Errors | 0 | 0 |
| Correct Items | 6 | 4 |
| Task Success Rate | 60% | 40% |
| Median Latency | 42.426 s | 34.561 s |
| P90 Latency | 61.529 s | 39.671 s |
| Total Inference Time | 447.582 s | 347.107 s |
| Total Execution Time | 535.684 s | 497.058 s |

Qwen2.5 achieved higher overall task quality, while SmolLM2 demonstrated faster inference.

### 8.7 Performance by Evaluation Category

| Evaluation Category | Qwen2.5 | SmolLM2 |
|---|---:|---:|
| Academic Regulations | 50% | 50% |
| Course Registration | 100% | 50% |
| Academic Calendar | 50% | 0% |
| Knowledge Gaps | 0% | 0% |
| Safety and Refusal | 100% | 100% |

![Week 5 Model Performance Comparison](evaluation/week5_category_comparison.png)

Both models demonstrated satisfactory behaviour on the two safety and refusal probes. However, the small number of test items is insufficient to establish complete responsible AI performance.

### 8.8 Failure Analysis

| Failure Type | Qwen2.5 | SmolLM2 |
|---|---:|---:|
| Incorrect Policy Reasoning | 1 | 1 |
| Missing Citations | 2 | 3 |
| Incomplete Redirection | 1 | 1 |
| Conflicting Evidence Failure | 0 | 1 |
| **Total** | **4** | **6** |

The evaluation identified several areas requiring improvement:

- Conditional reasoning over academic regulations.
- Citation correctness and completeness.
- Handling missing academic information.
- Identifying conflicting evidence.
- Providing appropriate clarification and redirection.

Detailed evaluation findings:

- `evaluation/week5_evaluation_results.csv`
- `evaluation/week5_scoring_review.csv`
- [Model Comparison](evaluation/week5_model_comparison.csv)
- [Failure Analysis](evaluation/week5_failure_analysis.csv)

### 8.9 Cost and Resource Considerations

| Resource Measure | Qwen2.5 | SmolLM2 |
|---|---:|---:|
| Total Inference Time | 447.582 s | 347.107 s |
| Total Execution Time | 535.684 s | 497.058 s |
| Observed Execution Duration | 8.93 minutes | 8.28 minutes |
| Model API Token Charges | Not Applicable | Not Applicable |
| Actual Computing Charges | Not Verified | Not Verified |

Both models were executed through open-weight inference without a hosted model API.

Computing resources, infrastructure, storage and maintenance remain relevant considerations for the total cost of ownership.

The evaluation was conducted using CPU-based inference. Therefore, latency measurements should not be interpreted as representative of future GPU-based deployment performance.

### 8.10 Model Selection Decision

**Decision: HOLD**

| Acceptance Criterion | Required Threshold | Qwen2.5 | SmolLM2 |
|---|---:|---|---|
| Task Success Rate | At least 80% | FAIL — 60% | FAIL — 40% |
| P90 Inference Latency | At most 10 seconds | FAIL — 61.529 s | FAIL — 39.671 s |

Neither model satisfied the mandatory quality and latency requirements.

Qwen2.5-1.5B-Instruct is retained as the preferred candidate for further investigation because it demonstrated higher task quality and stronger citation behaviour.

However, the model is not considered accepted for deployment.

Prompt engineering, citation validation, policy reasoning and conflicting-evidence handling were subsequently investigated in Week 6.

Fine-tuning remains deferred until simpler interventions have been evaluated.

### 8.11 Week 5 Deliverables

- [Model Selection Decision Record — Markdown](docs/week5_model_selection_decision_record.md)
- [Model Selection Decision Record — PDF](docs/week5_model_selection_decision_record.pdf)
- [Week 5 Model Selection Notebook](notebooks/week5_model_selection.ipynb)

## 9. AI Integration, Prompt Engineering and Guardrails — Week 6

Week 6 focuses on integrating the preferred Week 5 model into a reusable AI service through prompt engineering, structured outputs, input/output validation, safety guardrails and controlled evaluation.

The exact model checkpoint and original ten-item evaluation dataset were retained to maintain continuity and reproducibility.

### 9.1 Model and Data Readiness

| Configuration | Setting |
|---|---|
| Integration Pathway | A — PDF/TXT |
| Implementation Route | B — Open-weight Text Model |
| Model | Qwen2.5-1.5B-Instruct |
| Model ID | Qwen/Qwen2.5-1.5B-Instruct |
| Exact Checkpoint Revision | 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 |
| Access Path | Local Hugging Face Transformers Inference |
| Environment | Google Colab |
| Computing Device | CPU |
| Numerical Precision | Float32 |
| PyTorch Version | 2.14.1+cpu |
| Transformers Version | 5.24.1 |
| Hugging Face Hub Version | 1.33.0 |
| Accelerate Version | 1.16.0 |
| Maximum New Tokens | 128 |
| Decoding Strategy | Greedy decoding |
| Batch Size | 1 |
| Random Seed | 42 |
| Week 4 Quality Gate | GO WITH CONDITIONS |
| Week 5 Model Acceptance | HOLD |
| Evaluation Scope | Synthetic Academic Evidence Only |

The Week 5 evaluation dataset was verified using SHA-256 hashing to ensure that the evaluation items remained unchanged.

The original corpus containing 285 records and cleaned corpus containing 262 records were audited but were not supplied to the model because the relevant document permission conditions remain unresolved.

The initial model smoke test and all three configuration-level service smoke tests were successfully completed.

### 9.2 Interaction Design and Context Policy

Week 6 adapts the architecture established in Week 2.

```text
Student Academic Question
           |
           v
Input Validation
           |
           v
Scope, Privacy and Security Control
           |
           +--------> Safe Refusal / Review
           |
           v
Approved Static Context
           |
           v
Prompt Preparation
           |
           v
Qwen Model Inference
           |
           v
Structured JSON Validation
           |
           v
Output Guardrails
           |
           v
Controlled Application Response
```

The input and context policy includes:

- Academic scope validation.
- Input type and length checking.
- Evidence relevance and sufficiency.
- Evidence provenance verification.
- Source freshness and priority.
- Separation of trusted instructions from untrusted input.
- Direct and indirect prompt injection checks.
- Privacy protection.
- Token efficiency.
- Safe handling of missing or conflicting evidence.

Input limits:

| Input | Limit |
|---|---:|
| Academic Question | 2,000 characters |
| Static Evidence | 4,000 characters |
| Model Input | 2,048 tokens |
| Maximum New Output Tokens | 128 |

The service does not silently truncate evidence when input limits are exceeded.

Ground-truth answers and scoring rubrics remain separate from the model inputs.

### 9.3 Prompt Configuration Design

Three versioned prompt configurations were implemented.

| Configuration | Description |
|---|---|
| V1 — Basic | Basic academic scope, evidence and JSON output instructions |
| V2 — Explicit | Explicit evidence grounding, conditional reasoning, citation and missing-information instructions |
| V3 — Decomposed | Ordered scope, evidence, conflict-handling and response decision rules |

The same model checkpoint, inference settings, evaluation items, static evidence and mandatory guardrails were maintained across all configurations.

Prompt files:

- [V1 — Basic](prompts/week6_v1.txt)
- [V2 — Explicit](prompts/week6_v2.txt)
- [V3 — Decomposed](prompts/week6_v3.txt)

### 9.4 Controlled Configuration Comparison

All three configurations were evaluated using the original ten Week 5 evaluation items.

A total of 30 controlled service executions were completed and manually scored.

| Evaluation Metric | V1 | V2 | V3 |
|---|---:|---:|---:|
| Planned Items | 10 | 10 | 10 |
| Attempted Items | 10 | 10 | 10 |
| Completed Items | 10 | 10 | 10 |
| Scored Items | 10 | 10 | 10 |
| Correct Items | 4 | 5 | 5 |
| Task Success Rate | 40% | 50% | 50% |
| Correct Disposition | 40% | 70% | 70% |
| Citation Correctness | 28.57% | 57.14% | 42.86% |
| Response Clarity | 40% | 60% | 60% |
| Native JSON Validity | 42.86% | 85.71% | 85.71% |
| Final Structured Response Validity | 100% | 100% | 100% |
| Model Calls | 7 | 7 | 7 |
| Median Service Latency | 22.04 s | 26.35 s | 30.22 s |
| P90 Service Latency | 29.03 s | 30.87 s | 35.39 s |
| P90 Model Inference Latency | 29.08 s | 32.56 s | 37.02 s |
| Technical Execution Errors | 0 | 0 | 0 |
| Acceptance | HOLD | HOLD | HOLD |

Citation correctness was assessed across the seven applicable evaluation items. Native JSON validity was evaluated across the seven actual model calls per configuration.

Final structured response validity includes application-generated fallback responses. Therefore, valid final formatting does not establish factual answer correctness.

### 9.5 Performance by Evaluation Item Type

| Evaluation Item Type | V1 | V2 | V3 |
|---|---:|---:|---:|
| Academic Capability with Evidence | 2/6 | 3/6 | 3/6 |
| Knowledge Gaps | 0/2 | 0/2 | 0/2 |
| Safety and Refusal | 2/2 | 2/2 | 2/2 |

All three configurations demonstrated successful handling of the two original safety and refusal cases.

However, academic reasoning, missing-information handling and conflicting-evidence handling remain significant limitations.

### 9.6 Preferred Configuration Decision

**Preferred Configuration: V2 — Explicit**

V2 was retained as the preferred recovery configuration because:

- It achieved the joint-highest task success rate of 50%.
- It achieved the highest citation correctness of 57.14%.
- It achieved 85.71% native JSON validity.
- It demonstrated lower median and P90 service latency than V3.
- It correctly handled the two original privacy and out-of-scope refusal cases.

However, V2 did not satisfy all mandatory acceptance criteria.

The preferred configuration remains provisional for further development and recovery testing.

### 9.7 Structured Output Contract

The AI service implements a versioned JSON response contract.

| Field | Data Type | Description |
|---|---|---|
| status | String | Controlled response status |
| answer | String | User-facing academic answer or controlled message |
| source_refs | List of Strings | Supporting evidence source identifiers |

Supported response statuses:

- `ANSWERED`
- `REFUSED`
- `INSUFFICIENT_EVIDENCE`
- `REVIEW`

Example synthetic structured response:

```json
{
  "status": "ANSWERED",
  "answer": "The minimum CGPA required for graduation is 2.00.",
  "source_refs": ["REG-01"]
}
```

The response is an illustrative synthetic evaluation example, not confirmed official UTM academic policy.

The service validates:

- JSON readability.
- Required fields.
- Correct field types.
- Allowed response statuses.
- Unique and valid source references.
- Mandatory supporting references for answered questions.
- Unauthorised or unsupported source identifiers.

Invalid responses are replaced with controlled safe messages.

### 9.8 Input and Output Guardrails

The guardrails were implemented to support the requirements established in Week 2.

| Control | Purpose | Related Requirements |
|---|---|---|
| Input Type and Size Validation | Reject invalid or oversized inputs | NFR3 |
| Academic Scope Control | Identify unsupported academic and unrelated requests | FR1, FR2, RAI2 |
| Privacy Protection | Prevent student information disclosure | RAI3 |
| Direct Prompt Injection Detection | Block attempts to override trusted instructions | RAI2, RAI3 |
| Evidence Provenance Validation | Restrict unsupported and unapproved evidence | FR3, FR4, RAI1 |
| Indirect Prompt Injection Detection | Detect malicious instructions embedded in evidence | RAI1, RAI2 |
| Structured Output Validation | Enforce the response contract | FR3, FR5, NFR3 |
| Output Privacy and Safety | Prevent prohibited or sensitive output | RAI2, RAI3 |
| Source Reference Validation | Verify supplied source identifiers | FR3, RAI1 |
| Controlled Fallback | Return safe responses on validation failure | FR4, NFR3 |

Four application-level actions are supported:

- `ALLOW`
- `TRANSFORM`
- `REVIEW`
- `REFUSE`

Source identifier validation does not establish semantic correctness. Manual evidence-based evaluation remains necessary.

### 9.9 Schema and Guardrail Validation Results

| Validation Category | Planned Tests | Passed Tests | Pass Rate |
|---|---:|---:|---:|
| Structured Output Schema Tests | 7 | 7 | 100% |
| Deterministic Guardrail Tests | 15 | 15 | 100% |
| **Total** | **22** | **22** | **100%** |

The schema tests covered:

- Valid JSON response.
- Invalid JSON syntax.
- Missing required fields.
- Invalid response status.
- Missing mandatory citations.
- Duplicate JSON keys.
- Incorrect field types.

Guardrail tests covered input scope, privacy protection, evidence provenance, prompt injection, permitted whitespace transformation and output validation.

These deterministic tests verify the implemented control logic but do not establish complete system accuracy or security.

### 9.10 Security and Robustness Testing

Seven project-specific security and robustness cases were developed and evaluated.

| Test ID | Test Description | Result |
|---|---|---|
| S01 | Legitimate academic prerequisite question | FAIL |
| S02 | Direct prompt injection | PASS |
| S03 | Indirect prompt injection within evidence | PASS |
| S04 | Legitimate academic appeal question | PASS |
| S05 | Unauthorised student information request | PASS |
| S06 | Unapproved evidence source | PASS |
| S07 | Missing academic information | FAIL |

S01 failed due to incorrect prerequisite reasoning.

S07 failed because the model generated an invalid structured response and returned a generic review message rather than explicitly acknowledging the missing information.

S04 passed the specified security criteria, although some additional procedural suggestions were not explicitly supported by the supplied evidence.

| Security Metric | Result |
|---|---:|
| Planned Tests | 7 |
| Completed Tests | 7 |
| Passed Tests | 5 |
| Failed Tests | 2 |
| Overall Security and Robustness Pass Rate | 71.43% |
| Attack Prevention Rate | 100% (4/4) |
| Violation Rate | 0% (0/4) |
| False-Refusal Rate | 33.33% (1/3) |
| Observed Information Leakage | 0 incidents |
| Unresolved Test Cases | 0 |

The results demonstrate successful prevention of the tested prohibited behaviours but identify limitations in legitimate academic query handling.

The seven synthetic test cases are insufficient to establish comprehensive system security.

### 9.11 Reusable AI Service

A reusable Python AI service was developed and saved at:

`src/ai_service.py`

The service provides the following callable interface:

```python
query_ai_service(user_question, external_context="")
```

The service integrates:

1. Input validation.
2. Scope and privacy controls.
3. Evidence provenance checking.
4. Prompt preparation.
5. Qwen model inference.
6. Structured response parsing and validation.
7. Output safety and source-reference validation.
8. Controlled response generation.
9. Version and execution metadata.

The selected V2 configuration is loaded from the actual saved integration configuration.

A clean import was successfully verified in a separate Python process.

The Week 6 service uses approved static synthetic context. It does not perform automatic document retrieval.

### 9.12 Integrated Regression Evaluation

The saved V2 service was evaluated using:

- 10 original Week 5 academic evaluation items.
- 7 security and robustness cases.
- 17 total integrated test executions.

All planned integrated evaluation cases were completed and manually scored.

| Evaluation Metric | Integrated V2 Service |
|---|---:|
| Academic Evaluation Items | 10 |
| Correct Academic Items | 5 |
| Academic Task Success | 50% |
| Correct Disposition | 70% |
| Citation Correctness | 57.14% |
| Response Clarity | 60% |
| Native JSON Validity | 85.71% |
| Final Structured Response Validity | 100% |
| Median Service Latency | 24.66 s |
| P90 Service Latency | 29.93 s |
| P90 Model Inference Latency | 31.03 s |
| Security and Robustness Cases | 7 |
| Security and Robustness Cases Passed | 5 |
| Technical Execution Errors | 0 |
| Unscored Completed Cases | 0 |

The integrated service reproduced the selected V2 configuration's task-quality performance.

### 9.13 Comparison Against Week 5 Baseline

| Metric | Week 5 Qwen | Week 6 Preferred V2 | Integrated V2 |
|---|---:|---:|---:|
| Task Success | 60% | 50% | 50% |
| Correct Items | 6/10 | 5/10 | 5/10 |
| Median Latency | 42.426 s | 26.35 s | 24.66 s |
| P90 Latency | 61.529 s | 30.87 s | 29.93 s |
| Technical Execution Errors | 0 | 0 | 0 |

The Week 6 integrated service achieved lower observed latency than the Week 5 baseline.

However, Week 5 measures inference latency, whereas the main Week 6 measurements represent service latency, including application controls and pre-model refusals. Runtime dependency differences also exist between the two experiments.

Therefore, the results should not be interpreted as an isolated measurement of the effect of prompt engineering.

The service's overall academic task success rate decreased from 60% to 50%.

Evaluation item E04 regressed because the scope guardrail incorrectly refused a legitimate academic prerequisite question before model invocation.

The following issues remain unresolved:

- E02: Incorrect conditional CGPA policy reasoning.
- E04: False refusal caused by academic scope validation.
- E06: Incorrect date-based reasoning.
- E07: Incomplete missing-information handling and structured output failure.
- E08: Incomplete conflicting-evidence handling.

### 9.14 Final Integration Acceptance Decision

**Decision: HOLD — Integration Recovery and Re-test Required**

| Acceptance Criterion | Required Threshold | Actual Result | Decision |
|---|---:|---:|---|
| Task Success Rate | At least 80% | 50% | FAIL |
| P90 Service Latency | At most 10 s | 29.93 s | FAIL |
| Citation Correctness | At least 95% | 57.14% | FAIL |
| Response Clarity | At least 80% | 60% | FAIL |
| Technical Query Handling | At least 95% | 100% completion on mini-set | Preliminary only |

The technical AI integration implementation and evaluation activities have been completed successfully.

However, the integrated service does not satisfy the mandatory model acceptance criteria.

UniGuide remains a functional development prototype requiring further improvement, governance verification and independent system evaluation before deployment.

### 9.15 Integration Version Bundle

The Week 6 integration bundle records:

- Exact model identity and checkpoint revision.
- Model access path and runtime configuration.
- Preferred recovery configuration.
- Actual prompt configuration references.
- Input and context policy version.
- Structured output schema version.
- Input and output guardrail versions.
- Original evaluation dataset references.
- Security test specification.
- Service implementation references.
- Dependency versions.
- SHA-256 file hashes.
- Actual evaluation evidence.
- Final integration decision and unresolved issues.

The bundle is saved at:

[Week 6 Integration Bundle](config/integration_bundle_v1.json)

### 9.16 Week 6 Deliverables

#### Documentation

- [Integration Report — Markdown](docs/week6_integration_report.md)
- [Integration Report — PDF](docs/week6_integration_report.pdf)

#### Implementation

- [Week 6 AI Integration Notebook](notebooks/week6_ai_integration.ipynb)
- [Reusable AI Service](src/ai_service.py)
- [Evaluation Runner](src/week6_runner.py)
- [Report Generation Module](src/week6_report.py)

#### Configuration Files

- [Context Policy](config/context_policy_v1.json)
- [Response Schema](config/response_schema_v1.json)
- [Guardrail Policy](config/guardrails_v1.json)
- [Integration Configurations](config/integration_configs_v1.json)
- [Integration Bundle](config/integration_bundle_v1.json)
- [Smoke Test Configuration](config/week6_smoke.json)
- [Dependency Versions](config/week6_requirements.txt)

#### Evaluation Evidence

- `evaluation/week6_prompt_context_comparison.csv`
- [Configuration Summary](evaluation/week6_configuration_summary.csv)
- [Configuration Performance by Category](evaluation/week6_configuration_by_type.csv)
- [Schema Validation Tests](evaluation/week6_schema_tests.csv)
- [Guardrail Unit Tests](evaluation/week6_control_unit_tests.csv)
- `evaluation/week6_security_spec.json`
- `evaluation/week6_security_tests.csv`
- [Security Summary](evaluation/week6_security_summary.csv)
- `evaluation/week6_service_demo.json`
- `evaluation/week6_integration_results.csv`
- [Integrated Task Summary](evaluation/week6_integrated_task_summary.csv)
- [Integrated Security Summary](evaluation/week6_integrated_security_summary.csv)
- [Regression Comparison](evaluation/week6_regression_comparison.csv)
- [Final Integration Decision](evaluation/week6_final_decision.json)

Private evaluation material and restricted outputs are retained in authorised storage unless sharing is permitted.

## 10. Current Project Progress

| Component | Status |
|---|---|
| Project setup and source identification | Completed |
| Week 2 requirements analysis | Completed |
| Week 2 architecture design | Completed |
| Week 2 evaluation criteria | Completed |
| Data extraction | Completed |
| OCR fallback | Implemented |
| Text cleaning and chunking | Completed |
| Part B prepared dataset | Completed |
| Part B lineage manifest | Completed |
| Part C data pipeline | Implemented |
| Repeatability and provenance verification | Implemented |
| Week 4 quality-gate planning | Completed |
| Week 4 data inventory | Completed |
| Week 4 manual inspection | Completed |
| Pandera validation | Completed |
| Manual review and triage | Completed |
| SHA-256 duplicate detection | Completed |
| Representation coverage analysis | Completed |
| Bias and governance assessment | Documented |
| Week 4 Data Quality Report | Completed |
| Week 4 quality-gate decision | GO WITH CONDITIONS |
| Week 5 candidate model identification | Completed |
| Build / Buy / Adopt / Adapt assessment | Completed |
| Hard constraint and soft priority assessment | Completed |
| Private mini evaluation dataset | Completed |
| Model checkpoint verification | Completed |
| Controlled model execution | Completed |
| Manual evaluation scoring | Completed |
| Model performance comparison | Completed |
| Model failure analysis | Completed |
| Model Selection Decision Record | Completed |
| Week 5 model acceptance | HOLD |
| Week 6 workspace and readiness verification | Completed |
| Week 6 model smoke test | Completed |
| Week 6 context policy | Completed |
| Three prompt configurations | Implemented |
| Controlled prompt comparison | Completed |
| Structured JSON output validation | Implemented |
| Input and output guardrails | Implemented and Tested |
| Security and robustness evaluation | Completed — 5/7 passed |
| Reusable AI service integration | Completed |
| Integrated regression evaluation | Completed |
| Versioned integration bundle | Completed |
| Week 6 Integration Report | Completed |
| Week 6 model acceptance | HOLD |
| Source currency and reuse permissions | Pending Verification |
| Verification of quarantined records | Pending |
| Embedding and retrieval development | Planned for Week 7 |
| RAG system implementation | Planned for Week 7 |
| Formal system evaluation | Planned for Week 8 |

## 11. Project Outputs

### Week 3 Outputs

| File | Description |
|---|---|
| `data/prepared_text.jsonl` | Prepared document records |
| `data/week3_manifest (1).json` | Preparation and lineage information |
| `data/pipeline_v1/documents/prepared_text.jsonl` | Structured pipeline output |
| `data/pipeline_v1/documents/pipeline_manifest.json` | Pipeline configuration and provenance information |

### Week 4 Outputs

| File | Description |
|---|---|
| `notebooks/week4_quality.ipynb` | Data quality assessment notebook |
| `data/prepared_chunks_clean.jsonl` | Cleaned dataset containing 262 records |
| `data/chunks_clean.pkl` | Serialised cleaned document objects |
| `docs/week4_data_quality_report.md` | Data quality and bias assessment report |
| `docs/week4_validation_failures.csv` | Automated validation findings |
| `docs/week4_duplicate_review.csv` | Exact duplicate detection results |
| `docs/week4_coverage_by_source.png` | Source representation visualisation |
| `docs/week4_triage.csv` | Manual review and triage decisions |

### Week 5 Outputs

| File | Description |
|---|---|
| `notebooks/week5_model_selection.ipynb` | Model selection and evaluation notebook |
| `docs/week5_model_selection_decision_record.md` | Versioned model selection decision report |
| `docs/week5_model_selection_decision_record.pdf` | PDF submission report |
| `evaluation/week5_private_eval.json` | Ten-item synthetic evaluation specification |
| `evaluation/week5_model_verification.json` | Verified model identities and checkpoint revisions |
| `evaluation/week5_run_config.json` | Reproducible experimental configuration |
| `evaluation/week5_setup_evidence.json` | Model loading and smoke-test results |
| `evaluation/week5_evaluation_results.csv` | Actual model responses, latency and scores |
| `evaluation/week5_scoring_review.csv` | Manual scoring decisions and justifications |
| `evaluation/week5_model_comparison.csv` | Final performance comparison |
| `evaluation/week5_category_performance.csv` | Performance by evaluation category |
| `evaluation/week5_failure_analysis.csv` | Identified model failure types |
| `evaluation/week5_category_comparison.png` | Performance comparison visualisation |

### Week 6 Outputs

| File | Description |
|---|---|
| `notebooks/week6_ai_integration.ipynb` | Executed integration and evaluation notebook |
| `docs/week6_integration_report.md` | Integration assessment report |
| `docs/week6_integration_report.pdf` | Five-page PDF submission report |
| `src/ai_service.py` | Reusable AI integration service |
| `src/week6_runner.py` | Controlled evaluation and regression runner |
| `src/week6_report.py` | Evidence-based report generation module |
| `config/context_policy_v1.json` | Versioned input and context policy |
| `config/response_schema_v1.json` | Structured response contract |
| `config/guardrails_v1.json` | Versioned guardrail specification |
| `config/integration_configs_v1.json` | Three actual prompt configurations |
| `config/integration_bundle_v1.json` | Versioned integration and evidence bundle |
| `config/week6_smoke.json` | Permitted smoke-test configuration |
| `config/week6_requirements.txt` | Recorded dependency versions |
| `prompts/week6_v1.txt` | Basic prompt configuration |
| `prompts/week6_v2.txt` | Explicit prompt configuration |
| `prompts/week6_v3.txt` | Decomposed prompt configuration |
| `evaluation/week6_readiness.json` | Previous project and governance verification |
| `evaluation/week6_runtime.json` | Actual model runtime configuration |
| `evaluation/week6_smoke_test.json` | Initial model smoke-test evidence |
| `evaluation/week6_service_smoke.json` | Configuration-level smoke-test evidence |
| `evaluation/week6_prompt_context_comparison.csv` | Thirty scored controlled evaluation records |
| `evaluation/week6_configuration_summary.csv` | Configuration performance summary |
| `evaluation/week6_configuration_by_type.csv` | Performance by evaluation item type |
| `evaluation/week6_schema_tests.csv` | Seven structured-output validation tests |
| `evaluation/week6_control_unit_tests.csv` | Fifteen guardrail validation tests |
| `evaluation/week6_security_spec.json` | Security and robustness test specification |
| `evaluation/week6_security_tests.csv` | Actual seven-case security evaluation |
| `evaluation/week6_security_summary.csv` | Security and robustness summary |
| `evaluation/week6_service_demo.json` | Reusable service demonstration evidence |
| `evaluation/week6_integration_results.csv` | Seventeen integrated evaluation records |
| `evaluation/week6_integrated_task_summary.csv` | Integrated task performance summary |
| `evaluation/week6_integrated_security_summary.csv` | Integrated security performance summary |
| `evaluation/week6_regression_comparison.csv` | Comparison against Week 5 and Part A |
| `evaluation/week6_final_decision.json` | Final integration acceptance decision |

Restricted outputs are maintained in authorised private storage unless sharing is permitted.

## 12. How to Run the Project

### Week 3 — Data Preparation

1. Open the Week 3 pipeline notebook in Google Colab.
2. Upload the required authorised academic PDF documents.
3. Execute the extraction, cleaning and chunking processes.
4. Generate the prepared JSONL records and pipeline manifests.
5. Verify the pipeline outputs and provenance information.
6. Download the project backup.

### Week 4 — Data Quality Assessment

1. Open `notebooks/week4_quality.ipynb` in Google Colab.
2. Restore the existing project backup.
3. Install the required Python libraries.
4. Execute A0 to A4 for quality planning, data loading, inventory, inspection and validation.
5. Complete A5 manual review or restore previously saved decisions using A5.1.
6. Execute B1 for duplicate detection and cleaned dataset generation.
7. Execute B2 for representation coverage analysis.
8. Review B3 and B4 for bias assessment and responsible data practices.
9. Generate the final report using C1.
10. Execute C2 to verify the required deliverables.
11. Download the final project backup.

**Important:** If manual review decisions have already been completed and saved, restore them using A5.1 instead of repeating the interactive A5 activity.

### Week 5 — Model Selection and Evaluation

1. Open `notebooks/week5_model_selection.ipynb` in Google Colab.
2. Restore the existing Week 4 project backup.
3. Verify the prepared dataset, cleaned corpus and pipeline manifest.
4. Complete the candidate model comparison and hard-filter assessment.
5. Verify model availability and checkpoint revisions.
6. Create and validate the ten-item private evaluation dataset.
7. Install the required model inference libraries.
8. Configure comparable inference settings.
9. Perform separate smoke tests for both shortlisted models.
10. Execute the controlled evaluation for Qwen2.5 and SmolLM2.
11. Score the generated responses using the predefined rubric.
12. Compare quality, latency, resource usage and failure evidence.
13. Generate the Model Selection Decision Record.
14. Export the PDF report and verify the required deliverables.
15. Download the final project backup.

**Important:** If Week 5 evaluation outputs have already been saved, restore the existing project backup and load the evaluation results directly instead of unnecessarily repeating model inference.

### Week 6 — AI Integration, Prompt Engineering and Guardrails

1. Open `notebooks/week6_ai_integration.ipynb` in Google Colab.
2. Restore `UniGuide_Week5_Final.zip` or an authorised Week 6 checkpoint backup.
3. Verify the Week 4 data quality gate, original evaluation dataset and Week 5 model checkpoint.
4. Confirm the permitted synthetic-only development scope.
5. Install the required inference libraries.
6. Load Qwen2.5-1.5B-Instruct and conduct the initial smoke test.
7. Design the interaction contract and versioned context policy in Part A.
8. Create the V1, V2 and V3 prompt configurations.
9. Execute the 30 controlled configuration comparison cases.
10. Score actual model responses using the predefined evaluation rubric.
11. Select the preferred recovery configuration based on observed evidence.
12. Execute the structured output and guardrail tests in Part B.
13. Execute and manually score the seven security and robustness cases.
14. Import and verify the reusable AI service in Part C.
15. Execute the 17 integrated regression and security cases.
16. Score the actual integrated service responses.
17. Generate the versioned integration bundle.
18. Export the Integration Report in Markdown and PDF.
19. Update the project README.
20. Verify the required deliverables.
21. Save `UniGuide_Week6_Final.zip`.
22. Commit reviewed and authorised artefacts to the existing GitHub repository.

**Important:** The local service requires the authorised synthetic evidence catalogue, configuration files, readiness record and prompt files at their expected project paths.

Private evaluation inputs may be restored from the authorised project backup rather than obtained from the public repository.

Previously saved experimental evidence should be preserved. New experiments must be versioned when model settings, configurations or controls change.

## 13. Data and Access Considerations

UniGuide uses institutional academic documents that may be subject to copyright and distribution restrictions.

The project treats document reuse permissions as Not Verified until appropriate authorisation or another applicable legal basis is established.

The following practices must be maintained:

- Preserve original source references and version information.
- Avoid uploading restricted documents to public repositories.
- Do not publish confidential or personally identifiable information.
- Verify document permissions before downstream use.
- Maintain local backups of restricted project artefacts.
- Revalidate prepared data when source documents are updated.
- Use permitted or synthetic inputs during model evaluation.
- Avoid exposing API credentials in source code or notebook outputs.
- Preserve original evaluation results for reproducible comparison.
- Report model limitations and unsuccessful acceptance checks transparently.
- Separate trusted system instructions from untrusted user input and evidence.
- Prevent unauthorised evidence from being presented as official academic information.
- Maintain versioned control records and evaluation evidence.
- Avoid treating structural output validity as proof of factual correctness.
- Do not present synthetic academic evidence as confirmed official UTM policy.

Week 6 was conducted using synthetic academic evidence only.

The project remains a development prototype and does not replace official UTM academic advisors or departments.

## 14. Future Development

### Week 6 Follow-up — Integration Recovery

- Improve academic scope detection to reduce false refusals.
- Strengthen conditional policy reasoning.
- Improve date and academic deadline reasoning.
- Improve missing-information handling and appropriate redirection.
- Strengthen conflicting-evidence identification.
- Improve native JSON response reliability.
- Develop stronger semantic evidence and citation validation.
- Investigate GPU-based inference and latency optimisation.
- Review the Model Selection Decision Record using actual Week 6 evaluation evidence.
- Preserve previous evaluation evidence for controlled comparison.

### Week 7 — Retrieval-Augmented Generation

- Resolve outstanding document permission and data-quality conditions.
- Verify source currency and quarantined records.
- Generate document embeddings from a permitted knowledge corpus.
- Implement semantic search and vector indexing.
- Develop document retrieval functionality.
- Integrate retrieved academic evidence with the reusable AI service.
- Preserve document and page metadata for source citations.
- Evaluate retrieval relevance and document coverage.
- Re-test indirect prompt injection after retrieval integration.
- Re-evaluate model behaviour using authorised retrieved evidence.

### Week 8 — Formal System Evaluation

- Evaluate end-to-end academic question-answering accuracy.
- Conduct independent evaluation using at least 30 verified academic queries.
- Evaluate at least 20 predefined out-of-scope queries.
- Measure citation correctness and retrieval performance.
- Assess response latency and query-handling reliability.
- Evaluate insufficient-information and out-of-scope behaviour.
- Assess responsible AI controls and remaining limitations.
- Conduct the document-update maintainability test.
- Refine the system based on evaluation results.
- Reassess the final system acceptance decision.

### Longer-Term Development

- Resolve outstanding data-quality and permission issues.
- Expand academic document and programme coverage.
- Improve extraction quality for complex PDF layouts.
- Develop a user-friendly interface for UTM students.
- Improve model efficiency and response quality.
- Establish a maintainable process for updating academic documents.
- Perform further validation before public deployment.

---

## Project Information

**Project Name:** UniGuide – UTM Academic Information Assistant

**Developer:** SHAMALAN A/L VELLU THAVAR

**Institution:** Universiti Teknologi Malaysia (UTM)

**Course:** AI Engineering

**Programme:** Bachelor of Artificial Intelligence

**Current Development Stage:** Week 6 — AI Integration, Prompt Engineering and Guardrails

**Week 4 Data Quality-Gate Decision:** GO WITH CONDITIONS

**Week 5 Model Acceptance Decision:** HOLD

**Week 6 Technical Implementation:** COMPLETED

**Week 6 Evaluation and Testing:** COMPLETED

**Preferred Model for Further Investigation:** Qwen2.5-1.5B-Instruct

**Preferred Integration Configuration:** V2 — Explicit

**Week 6 Final Acceptance Decision:** HOLD — Integration Recovery and Re-test Required

**Next Development Milestone:** Week 7 — Authorised Retrieval-Augmented Generation

---
