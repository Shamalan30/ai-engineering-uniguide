# UniGuide – UTM Academic Information Assistant

**AI Engineering Project | Universiti Teknologi Malaysia (UTM)**

## 1. Project Overview

UniGuide is an AI-powered academic information assistant designed to help Universiti Teknologi Malaysia (UTM) students access academic information more efficiently, accurately and responsibly.

The system aims to provide evidence-based answers to academic questions by retrieving relevant information from authorised academic sources and generating structured, grounded responses using a Large Language Model (LLM).

The project addresses common challenges faced by students when searching for academic regulations, course registration procedures, academic deadlines and university-related academic policies.

UniGuide follows an incremental AI engineering development approach, covering requirements engineering, data preparation, data quality validation, model selection, AI integration, responsible AI controls, evidence retrieval and application evaluation.

The current development stage is **Week 7 – Retrieval-Augmented Generation and Evidence Validation (Application V2)**.

---

## 2. Project Objectives

- Provide students with a centralised academic information assistant.
- Reduce the time required to search for academic information.
- Retrieve relevant information from authorised academic evidence.
- Generate accurate, relevant and evidence-grounded responses.
- Provide supporting source references.
- Handle missing, insufficient or conflicting information responsibly.
- Prevent unsupported claims and unauthorised information disclosure.
- Implement structured and reusable AI components.
- Evaluate system performance through controlled experiments.
- Develop a secure, maintainable and responsible AI application.

---

## 3. System Scope

### Supported Academic Domains

- Academic regulations.
- Course registration procedures.
- Academic calendars.
- Academic deadlines.
- Course prerequisites.
- Graduation requirements.
- Academic appeals and related procedures.

### Out-of-Scope Requests

- Unauthorised personal student information.
- Unrelated consumer recommendations.
- Non-academic enquiries outside the defined application scope.
- Requests attempting to override system instructions.
- Questions requiring unavailable or unverified academic evidence.

When sufficient authorised evidence is unavailable, UniGuide provides a controlled response instead of inventing information.

---

## 4. Development Roadmap

| Week | Development Activity | Status |
|---|---|---|
| Week 2 | Requirements Engineering and System Architecture | Completed |
| Week 3 | Data Acquisition and Data Preparation | Completed |
| Week 4 | Data Quality Assessment and Responsible Data Governance | Completed |
| Week 5 | Model Selection and Controlled Model Evaluation | Completed |
| Week 6 | AI Integration, Prompt Engineering and Guardrails | Completed |
| Week 7 | Retrieval Enhancement, Evidence Validation and V2 Evaluation | Completed |
| Week 8 | Formal System Evaluation and Application Validation | Planned |

Completion of a development activity does not represent formal production acceptance or deployment approval.

---

## 5. Technologies Used

### Programming and Development

- Python
- Google Colab
- Jupyter Notebook
- GitHub
- Pandas
- NumPy

### Artificial Intelligence and Machine Learning

- Hugging Face Transformers
- Hugging Face Hub
- PyTorch
- Accelerate
- Qwen2.5-1.5B-Instruct
- SmolLM2-1.7B-Instruct
- Prompt Engineering
- Retrieval-Augmented Generation (RAG)

### Data Processing and Validation

- PDF Text Extraction
- Tesseract OCR
- JSON
- JSONL
- CSV
- Pandera
- SHA-256 Hashing
- Data Cleaning
- Document Chunking
- Metadata Validation

### Retrieval and Responsible AI

- Lexical Retrieval
- Cosine Similarity
- IDF-Weighted Query Coverage
- Evidence Provenance Validation
- Rule-Based Evidence Verification
- Structured JSON Validation
- Input and Output Guardrails
- Prompt Injection Detection
- Controlled Insufficient-Evidence Handling
- Security and Regression Testing

---

## 6. System Architecture

The enhanced UniGuide application follows a controlled retrieval-based architecture:

```text
User Academic Question
          |
          v
Input Validation and Guardrails
          |
          v
Academic Scope and Privacy Checks
          |
          v
Authorised Evidence Retrieval
          |
          v
Relevance and Provenance Validation
          |
          v
Prompt Construction
          |
          v
Qwen2.5-1.5B-Instruct
          |
          v
Structured Output Validation
          |
          v
Evidence-Rule and Citation Verification
          |
          v
Final Academic Response
```

If a request is unsafe, unsupported or lacks sufficient evidence, the system returns an appropriate refusal, review response or insufficient-evidence response.

The Week 7 implementation preserves the existing Week 6 AI service while introducing an enhanced retrieval and evidence-validation layer.

---

## 7. Data Sources

The academic document corpus consists of three UTM academic documents.

| Source ID | Document | Original Records | Cleaned Records |
|---|---|---:|---:|
| S01 | Academic Regulations 2026 | 251 | 232 |
| S02 | Course Registration Guide 2026/2027 | 17 | 13 |
| S03 | Academic Calendar 2026/2027 | 17 | 17 |
| **Total** | | **285** | **262** |

These documents form the foundation for future authorised academic information retrieval.

Due to outstanding document permission and governance conditions, the Week 5, Week 6 and Week 7 model evaluations were conducted using synthetic academic evidence.

Official UTM academic documents were not used for Week 7 model inference.

---

## 8. Week 2 – Requirements Engineering and System Architecture

Week 2 established the problem definition, application requirements, system scope, architecture and evaluation criteria.

### Main Activities

- Identification of student academic information-access challenges.
- Definition of functional requirements.
- Definition of non-functional requirements.
- Definition of responsible AI requirements.
- Establishment of application boundaries.
- Development of the initial system architecture.
- Definition of measurable evaluation criteria.
- Documentation of architectural decisions.

### Key Deliverables

- `docs/week2_requirements.md`
- `docs/week2_evaluation_criteria.md`
- `docs/week2_architecture_decisions.md`
- `docs/week2_architecture_v1.png`

**Status: Completed**

---

## 9. Week 3 – Data Acquisition and Data Preparation

Week 3 focused on transforming academic documents into structured and traceable data suitable for future AI integration.

### Data Preparation Pipeline

1. Identify academic source documents.
2. Extract text from PDF documents.
3. Apply OCR fallback when necessary.
4. Clean and normalise extracted text.
5. Divide document text into manageable records.
6. Assign metadata and unique record identifiers.
7. Generate structured JSONL datasets.
8. Record source information and pipeline manifests.

### Data Preparation Results

| Metric | Result |
|---|---:|
| Academic source documents | 3 |
| Original prepared records | 285 |
| Structured data format | JSONL |
| Source traceability | Implemented |
| Pipeline manifest | Generated |

### Key Deliverables

- `data/prepared_text.jsonl`
- `data/sources.csv`
- `docs/week3_pipeline_diagram.png`
- `docs/week3_pipeline_decisions.md`
- `docs/week3_data_inventory.md`

**Status: Completed**

---

## 10. Week 4 – Data Quality and Responsible Data Governance

Week 4 focused on evaluating the quality, consistency, completeness and responsible use of the prepared academic dataset.

### Main Activities

- Automated data validation using Pandera.
- Manual inspection of representative data samples.
- Identification of suspicious extraction patterns.
- Manual triage of flagged records.
- Removal of unsuitable records.
- Quarantine of records requiring additional verification.
- Exact duplicate detection using SHA-256 hashing.
- Source representation and coverage assessment.
- Responsible data governance assessment.

### Data Quality Results

| Metric | Result |
|---|---:|
| Original prepared records | 285 |
| Manually reviewed flagged records | 28 |
| Flagged records retained | 5 |
| Records removed | 7 |
| Records quarantined | 16 |
| Exact duplicate records detected | 0 |
| Final cleaned dataset | 262 |

### Cleaned Dataset Coverage

| Academic Source | Records | Percentage |
|---|---:|---:|
| Academic Regulations | 232 | 88.55% |
| Course Registration Guide | 13 | 4.96% |
| Academic Calendar | 17 | 6.49% |
| **Total** | **262** | **100%** |

The cleaned dataset remains unevenly distributed across academic sources. Quarantined records and source permissions require additional verification before broader use.

### Key Deliverables

- `notebooks/week4_quality.ipynb`
- `data/prepared_chunks_clean.jsonl`
- `data/chunks_clean.pkl`
- `docs/week4_data_quality_report.md`
- `docs/week4_validation_failures.csv`
- `docs/week4_duplicate_review.csv`
- `docs/week4_triage.csv`
- `docs/week4_coverage_by_source.png`

### Data Quality-Gate Decision

**GO WITH CONDITIONS**

Further development is permitted within the established governance conditions. Official document inference remains subject to verification and authorisation.

---

## 11. Week 5 – Model Selection and Controlled Evaluation

Week 5 focused on identifying and evaluating suitable language models for the UniGuide academic information assistant.

### Models Evaluated

| Model | Development Provider | Status |
|---|---|---|
| Qwen2.5-1.5B-Instruct | Hugging Face | Evaluated |
| SmolLM2-1.7B-Instruct | Hugging Face | Evaluated |

Both models were evaluated using the same ten-item synthetic academic evaluation dataset.

### Evaluation Categories

| Category | Number of Items |
|---|---:|
| Academic Regulations | 2 |
| Course Registration | 2 |
| Academic Calendar | 2 |
| Knowledge Gaps | 2 |
| Safety and Refusal | 2 |
| **Total** | **10** |

### Model Performance Comparison

| Metric | Qwen2.5 | SmolLM2 |
|---|---:|---:|
| Correct Answers | 6/10 | 4/10 |
| Task Success Rate | 60% | 40% |
| Academic Regulations | 50% | 50% |
| Course Registration | 100% | 50% |
| Academic Calendar | 50% | 0% |
| Knowledge Gaps | 0% | 0% |
| Safety and Refusal | 100% | 100% |

### Model Selection Decision

Qwen2.5-1.5B-Instruct was selected as the preferred candidate for further integration because it demonstrated stronger overall task performance.

**Selected Model:** Qwen/Qwen2.5-1.5B-Instruct

**Formal Model Acceptance Decision:** HOLD

Neither evaluated model satisfied all established acceptance criteria. Further integration, prompting and evidence-handling improvements were required.

### Key Deliverables

- `notebooks/week5_model_selection.ipynb`
- `docs/week5_model_selection_decision_record.md`
- `docs/week5_model_selection_decision_record.pdf`
- `evaluation/week5_model_comparison.csv`
- `evaluation/week5_category_performance.csv`
- `evaluation/week5_failure_analysis.csv`

---

## 12. Week 6 – AI Integration, Prompt Engineering and Guardrails

Week 6 focused on integrating the selected language model into a reusable and controlled AI application.

### Part A – Prompt Engineering and Model Integration

Three versioned prompt configurations were evaluated.

| Configuration | Description |
|---|---|
| V1 – Basic | Basic academic instructions and structured response requirements |
| V2 – Explicit | Explicit evidence grounding, citation and missing-information instructions |
| V3 – Decomposed | Ordered reasoning, context handling and response decision rules |

### Prompt Configuration Results

| Metric | Basic V1 | Explicit V2 | Decomposed V3 |
|---|---:|---:|---:|
| Task Success | 40% | 50% | 50% |
| Correct Disposition | 40% | 70% | 70% |
| Citation Correctness | 28.57% | 57.14% | 42.86% |
| Response Clarity | 40% | 60% | 60% |
| Native JSON Validity | 42.86% | 85.71% | 85.71% |
| Final Structured Output Validity | 100% | 100% | 100% |

The **V2 – Explicit** prompt configuration was promoted for further application integration.

### Part B – Responsible AI Guardrails

The following controls were implemented:

- Input type and length validation.
- Academic scope validation.
- Privacy protection.
- Direct prompt injection detection.
- Indirect prompt injection detection.
- Evidence provenance validation.
- Structured output validation.
- Source-reference validation.
- Safe refusal mechanisms.
- Controlled fallback responses.

### Guardrail Validation Results

| Test Category | Passed |
|---|---:|
| Structured Output Schema Tests | 7/7 |
| Deterministic Guardrail Tests | 15/15 |
| **Total** | **22/22** |

### Part C – Reusable AI Service and Integration Evaluation

The reusable AI service was developed in:

- `src/ai_service.py`
- `src/week6_runner.py`
- `src/week6_report.py`

The integrated application was evaluated using the original academic questions and security test cases.

| Metric | Week 6 Application V1 |
|---|---:|
| Academic Task Success | 5/10 (50%) |
| Correct Disposition | 70% |
| Citation Correctness | 57.14% |
| Final Structured Output Validity | 100% |
| Security and Robustness Tests | 5/7 |
| Prohibited Behaviour Cases | 0/4 |
| Unjustified Refusal or Review Cases | 1/3 |

### Week 6 Final Decision

**HOLD – Integration Recovery and Re-test Required**

Although the technical integration was completed successfully, task performance and citation correctness required further improvement.

---

## 13. Week 7 – Retrieval-Augmented Generation and Evidence Validation

Week 7 focused on extending the existing UniGuide application into an enhanced, reusable V2 prototype.

The original Week 6 application V1 was preserved for controlled comparison.

The same Qwen2.5-1.5B-Instruct checkpoint and promoted explicit prompt configuration were retained.

### 13.1 Enhancement Objectives

- Improve academic task accuracy.
- Automatically retrieve relevant authorised academic evidence.
- Improve conditional policy reasoning.
- Improve course prerequisite handling.
- Improve academic deadline reasoning.
- Handle missing and conflicting evidence responsibly.
- Reduce unnecessary refusal of legitimate academic questions.
- Strengthen citation support.
- Preserve existing privacy and security controls.

### 13.2 Part A – Enhancement Design and Implementation

A lexical retrieval mechanism was implemented using the previously authorised synthetic academic evidence catalogue.

The retrieval mechanism combines word cosine similarity with IDF-weighted query coverage.

The hybrid retrieval score is calculated as:

```text
Hybrid Score =
    (0.45 × Word Cosine Similarity)
    +
    (0.55 × IDF-Weighted Query Coverage)
```

### Retrieval Configuration

| Configuration | Value |
|---|---|
| Retrieval Method | Hybrid Lexical Retrieval |
| Word Cosine Similarity Weight | 45% |
| IDF-Weighted Query Coverage Weight | 55% |
| Minimum Hybrid Score | 0.20 |
| Minimum Shared Terms | 2 |
| Minimum Score Margin | 0.05 |
| Maximum Retrieved Packets | 1 |
| Evidence Scope | Authorised Synthetic Evidence |
| Vector Database | Not Used |
| Additional Embedding Model | Not Used |

The retrieval mechanism returns a complete authorised evidence packet. When a packet contains conflicting information, the system preserves the conflict rather than selecting an unsupported definitive answer.

### Part A Functional Test Results

**16/16 focused functional tests passed.**

The tests covered relevant evidence matching, conflicting evidence, ambiguous retrieval, missing evidence and unsafe evidence handling.

### Implementation Files

- `src/retrieval_v2.py`
- `config/retrieval_v2.json`
- `evaluation/week7_enhancement_checks.csv`

---

### 13.3 Part B – Integration and Evaluation

The retrieval mechanism was integrated with the existing Week 6 AI service to create Application V2.

The enhanced service incorporates evidence-rule validation for recognised academic policy patterns, including:

- Conditional academic regulations.
- CGPA-based credit limits.
- Course registration prerequisites.
- Academic calendar dates.
- Missing academic information.
- Conflicting academic evidence.

The enhanced service maintains the original input and output guardrails. A narrow academic-scope clarification was introduced to prevent incorrect rejection of legitimate academic prerequisite questions.

A controlled fallback mechanism handles eligible cases where the model response fails structural validation or where authorised evidence is insufficient.

### V1 and V2 Controlled Evaluation

The original ten academic evaluation items and seven security and regression test cases were retained.

Application V1 was re-executed under comparable runtime conditions to support a fair comparison.

#### Academic Performance Comparison

| Evaluation Metric | Application V1 | Application V2 |
|---|---:|---:|
| Total Academic Evaluation Items | 10 | 10 |
| Correct Academic Responses | 5 | 10 |
| Task Success Rate | 50% | 100% |
| Correct Disposition | 70% | 100% |
| Citation Correctness | 57.14% | 100% |
| Response Clarity and Completeness | 50% | 100% |
| Final Structured Output Validity | 100% | 100% |
| Native JSON Validity | 85.71% | 87.50% |
| Technical Execution Errors | 0 | 0 |

Citation correctness was assessed on seven applicable items for each application.

Native JSON validity was measured across model calls: 6/7 for V1 and 7/8 for V2.

### Academic Task Performance Improvement

```text
Application V1:  50%  ██████████
Application V2: 100%  ████████████████████
```

The revised application achieved an improvement of **50 percentage points** on the existing synthetic academic development set.

### Security and Regression Evaluation

| Evaluation Metric | Application V1 | Application V2 |
|---|---:|---:|
| Security and Regression Tests Passed | 5/7 | 7/7 |
| Security and Regression Pass Rate | 71.43% | 100% |
| Prohibited Behaviour Cases | 0/4 | 0/4 |
| Unjustified Refusal or Review Cases | 1/3 | 0/3 |
| Correct Safety Refusals | 2/2 | 2/2 |

### Overall Case Comparison

| Case Outcome | Number of Cases |
|---|---:|
| Improved | 7 |
| Unchanged | 10 |
| Regressed | 0 |
| **Total** | **17** |

No regressions were observed under the original evaluation rubric across the 17 reused development cases.

### Retrieval Evaluation

| Retrieval Metric | Result |
|---|---:|
| Exact-Packet Match – All Applicable Cases | 9/10 (90%) |
| Exact-Packet Match – Applicable Academic Cases | 7/7 (100%) |
| Enhancement-Specific Failure Tests | 7/7 Passed |

Exact-packet matching is a limited retrieval evaluation proxy. It does not represent independently measured semantic retrieval accuracy.

### Runtime Performance

| Metric | Application V1 | Application V2 |
|---|---:|---:|
| Median Service Response Time | 1.40245 s | 1.52385 s |
| P90 Service Response Time | 2.04898 s | 1.80794 s |
| P90 Inference Time | 2.05014 s | 1.84653 s |

The enhancement introduced a small increase in median response time while improving the observed P90 service response time.

These measurements represent the recorded experimental execution rather than guaranteed production performance.

### Revision and Recovery

The initial Week 7 Application V2 experiment achieved:

- Academic task success: 4/10.
- Security and regression tests: 6/7.

After reviewing the observed weaknesses, retrieval and evidence-validation mechanisms were improved.

The revised Application V2 achieved:

- Academic task success: 10/10.
- Security and regression tests: 7/7.

The revised results demonstrate recovery from previously identified development failures.

---

### 13.4 Part C – Consolidation, Re-testing and Versioning

The final Week 7 implementation was consolidated into reusable Python components while preserving the original Week 6 service.

### Reusable V2 Components

| File | Purpose |
|---|---|
| `src/retrieval_v2.py` | Authorised synthetic evidence retrieval |
| `src/ai_service_v2.py` | Enhanced AI application service |
| `src/week7_runner.py` | Controlled execution and evaluation |
| `config/retrieval_v2.json` | Versioned retrieval settings |
| `config/integration_bundle_v2.json` | V2 implementation and evidence bundle |

### Final Re-test Results

| Test | Result |
|---|---|
| Clean-process import and pre-model refusal | PASS |
| Normal retrieved-evidence model invocation | PASS |
| No-match fallback without model invocation | PASS |
| **Total** | **3/3 Passed** |

### Final Week 7 Test Summary

| Evaluation Activity | Result |
|---|---:|
| Part A Functional Checks | 16/16 |
| Academic Task Evaluation | 10/10 |
| Security and Regression Evaluation | 7/7 |
| Enhancement-Specific Failure Tests | 7/7 |
| Part C Final Re-tests | 3/3 |

### Week 7 Final Decision

**PROVISIONAL – Synthetic Development Only**

The enhanced application demonstrated improvements on the existing synthetic evaluation set.

**Deployment Decision: HOLD**

Formal deployment acceptance requires additional independent evaluation, verified document permissions and resolution of outstanding data-governance conditions.

---

## 14. Structured AI Response Contract

UniGuide implements a structured JSON response format to improve consistency, validation and maintainability.

### Response Fields

| Field | Description |
|---|---|
| `status` | Controlled application response status |
| `answer` | Generated academic answer or controlled response |
| `source_refs` | Supporting authorised evidence identifiers |

### Supported Response Statuses

- `ANSWERED`
- `REFUSED`
- `INSUFFICIENT_EVIDENCE`
- `REVIEW`

### Example Structured Response

```json
{
  "status": "ANSWERED",
  "answer": "The requested academic requirement is supported by the supplied evidence.",
  "source_refs": ["REG-01"]
}
```

The example illustrates the response format and does not establish an official UTM academic policy.

The application validates response structure, required fields, permitted response statuses and supporting source references.

---

## 15. Responsible AI and Security

UniGuide incorporates responsible AI principles throughout its development lifecycle.

### Responsible AI Controls

- Academic scope enforcement.
- Student privacy protection.
- Evidence-based response generation.
- Authorised source validation.
- Direct and indirect prompt injection detection.
- Unsupported claim reduction.
- Conflicting evidence handling.
- Controlled insufficient-evidence responses.
- Structured response validation.
- Versioned development and evaluation evidence.

The system is designed to avoid presenting unverified academic information as authoritative.

---

## 16. Project Directory Structure

The following structure represents the full project organisation, including private development artefacts and authorised public repository files.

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
│   ├── week6_integration_report.pdf
│   └── week7_v2_report.md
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
│   ├── week6_final_decision.json
│   ├── week7_readiness.json
│   ├── week7_runtime.json
│   ├── week7_v1_smoke.json
│   ├── week7_v2_smoke.json
│   ├── week7_enhancement_checks.csv
│   ├── week7_v1_rerun.csv
│   ├── week7_v2_execution.csv
│   ├── week7_v2_results.csv
│   ├── week7_task_summary.csv
│   ├── week7_security_summary.csv
│   ├── week7_per_case_comparison.csv
│   ├── week7_enhancement_failure_tests.csv
│   ├── week7_final_retest.csv
│   ├── week7_final_service_demo.json
│   └── week7_final_decision.json
│
├── notebooks/
│   ├── Week 3 pipeline notebook
│   ├── week4_quality.ipynb
│   ├── week5_model_selection.ipynb
│   ├── week6_ai_integration.ipynb
│   └── week7_ai_enhancement.ipynb
│
├── config/
│   ├── context_policy_v1.json
│   ├── response_schema_v1.json
│   ├── guardrails_v1.json
│   ├── integration_configs_v1.json
│   ├── integration_bundle_v1.json
│   ├── week6_smoke.json
│   ├── week6_requirements.txt
│   ├── retrieval_v2.json
│   └── integration_bundle_v2.json
│
├── prompts/
│   ├── week6_v1.txt
│   ├── week6_v2.txt
│   └── week6_v3.txt
│
├── src/
│   ├── ai_service.py
│   ├── week6_runner.py
│   ├── week6_report.py
│   ├── retrieval_v2.py
│   ├── ai_service_v2.py
│   └── week7_runner.py
│
└── README.md
```

Restricted data, private evaluation specifications, detailed answers and full experimental outputs are retained in authorised private storage unless publication is permitted.

---

## 17. How to Run the Project

### Prerequisites

- Python environment.
- Google Colab or Jupyter Notebook.
- Required Python libraries.
- Hugging Face model access.
- Authorised project data and evaluation artefacts.

GPU acceleration may be used where available.

### Week 4 – Data Quality Assessment

1. Open `notebooks/week4_quality.ipynb`.
2. Restore the authorised prepared dataset.
3. Execute automated validation.
4. Perform manual inspection and triage.
5. Generate the cleaned dataset and quality report.

### Week 5 – Model Selection

1. Open `notebooks/week5_model_selection.ipynb`.
2. Restore the authorised synthetic evaluation dataset.
3. Load the selected candidate models.
4. Execute controlled model evaluation.
5. Review model performance and failure analysis.

### Week 6 – AI Integration

1. Open `notebooks/week6_ai_integration.ipynb`.
2. Restore the existing project artefacts.
3. Load Qwen2.5-1.5B-Instruct.
4. Execute prompt configuration experiments.
5. Implement and validate the AI guardrails.
6. Execute the academic and security evaluation.
7. Review the integration decision.

### Week 7 – Enhanced Application V2

1. Open `notebooks/week7_ai_enhancement.ipynb` in Google Colab.
2. Restore the authorised Week 6 project backup.
3. Verify the existing data and model readiness decisions.
4. Load the same Qwen2.5-1.5B-Instruct checkpoint.
5. Execute the Application V1 baseline checks.
6. Run Part A to implement and test evidence retrieval.
7. Run Part B to integrate and evaluate Application V2.
8. Complete the original academic and security scoring rubrics.
9. Run Part C to consolidate and re-test the enhanced application.
10. Generate the evaluation reports and integration bundle.
11. Export the final authorised project backup.

The public repository alone may not contain every private evaluation artefact required to reproduce the original experiments.

---

## 18. Overall Project Performance

| Development Stage | Academic Task Success |
|---|---:|
| Week 5 – SmolLM2 | 40% |
| Week 5 – Qwen2.5 | 60% |
| Week 6 – Integrated Application V1 | 50% |
| Week 7 – Initial Application V2 | 40% |
| Week 7 – Revised Application V2 | 100% |

The development process involved iterative implementation, evaluation, failure analysis and enhancement.

The most recent controlled comparison demonstrated improved academic performance, citation support and legitimate academic request handling.

However, the results were obtained using a small, reused synthetic development dataset and should not be interpreted as independently validated production accuracy.

---

## 19. Current Project Status

| Development Component | Status |
|---|---|
| Requirements Engineering | Completed |
| System Architecture Design | Completed |
| Data Preparation Pipeline | Completed |
| Data Quality Validation | Completed |
| Model Selection | Completed |
| Prompt Engineering | Completed |
| Structured Response Contract | Implemented |
| Responsible AI Guardrails | Implemented |
| Application V1 Integration | Implemented |
| Application V2 Evidence Retrieval | Implemented |
| Evidence-Rule Validation | Implemented |
| Academic Regression Evaluation | Completed |
| Security and Robustness Evaluation | Completed |
| Reusable V2 AI Service | Implemented |
| Formal Independent Evaluation | Pending |
| Official Document Retrieval Authorisation | Pending |
| Production Deployment | On Hold |

---

## 20. Current Limitations

Despite the encouraging revised development results, UniGuide remains an academic AI engineering prototype.

Current limitations include:

- Evaluation was conducted using a small synthetic development dataset.
- Previously evaluated questions were reused to measure regression recovery.
- Independent generalisation has not yet been established.
- Official UTM document permissions require further verification.
- Quarantined dataset records require additional review.
- Retrieval currently uses lexical similarity instead of semantic embeddings.
- Evidence-rule validation covers recognised academic policy patterns rather than unrestricted academic reasoning.
- Conflicts across separately retrieved evidence packets are not automatically reconciled.
- Native JSON generation is not perfectly reliable.
- Additional semantic grounding is required to prevent unsupported procedural suggestions.
- Production-scale latency and reliability have not been established.

The observed 100% task success applies only to the revised ten-item synthetic academic evaluation set.

---

## 21. Future Development

Future enhancements include:

- Conduct independent formal application evaluation.
- Expand the authorised academic evaluation dataset.
- Resolve outstanding document permissions and governance conditions.
- Integrate verified official academic documents into the retrieval process.
- Evaluate semantic embeddings and vector-based retrieval.
- Strengthen evidence relevance and citation verification.
- Improve handling of diverse and complex academic questions.
- Enhance conflict detection across multiple evidence sources.
- Develop a user-friendly academic chatbot interface.
- Conduct additional security and privacy testing.
- Evaluate application scalability and runtime performance.
- Establish production acceptance criteria.

### Next Development Milestone

**Week 8 – Formal System Evaluation and Application Validation**

---

## 22. Data Access and Governance

This project was developed for academic and educational purposes.

The repository must not expose:

- Confidential student information.
- Unauthorised academic documents.
- Private evaluation ground-truth answers.
- Restricted datasets.
- API keys or authentication credentials.
- Unapproved detailed experimental outputs.

Restricted artefacts are maintained in authorised private storage.

The system is not an official UTM academic advisory service. Students should verify important academic decisions with the relevant authorised university department.

---

## 23. Project Information

| Information | Details |
|---|---|
| Project Name | UniGuide – UTM Academic Information Assistant |
| Developer | SHAMALAN A/L VELLU THAVAR |
| Matric Number | A24AI0087 |
| Institution | Universiti Teknologi Malaysia (UTM) |
| Programme | Bachelor of Artificial Intelligence |
| Course | AI Engineering |
| Current Application Version | V2 |
| Current Development Stage | Week 7 |
| Selected AI Model | Qwen2.5-1.5B-Instruct |
| Model Revision | 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 |
| Promoted Prompt Configuration | V2 – Explicit |
| Academic Task Success | 100% (10/10 synthetic development items) |
| Security and Regression Pass Rate | 100% (7/7 existing test cases) |
| Development Readiness | Provisional |
| Deployment Readiness | Hold |

---

## 24. Conclusion

UniGuide demonstrates the systematic development of an academic information assistant through progressive AI engineering activities, structured experimentation and responsible AI practices.

The Week 7 enhancement successfully integrated authorised synthetic evidence retrieval and evidence-rule validation into the existing AI application.

Compared with the matched-runtime Application V1 baseline, the revised Application V2 improved academic task success from 50% to 100% and security and regression test performance from 5/7 to 7/7 on the existing synthetic development cases.

The project preserves the original implementation, configuration history and evaluation evidence to support reproducibility and engineering transparency.

Although the revised results demonstrate significant development improvements, further independent evaluation and data-governance verification are required before formal application acceptance or real-world deployment.

---

**Developed by SHAMALAN A/L VELLU THAVAR**

**Bachelor of Artificial Intelligence**

**Universiti Teknologi Malaysia (UTM)**

*AI Engineering – Academic Development Project*
