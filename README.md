# UniGuide – UTM Academic Information Assistant

## 1. Project Overview

UniGuide is an AI-powered academic information assistant designed to help Universiti Teknologi Malaysia (UTM) students access academic information more easily.

The system uses official UTM academic documents as its intended knowledge sources to provide relevant information about academic regulations, course registration and academic schedules.

The proposed system follows a Retrieval-Augmented Generation (RAG) architecture, combining document retrieval with language model-based answer generation to provide grounded and traceable academic responses.

The project follows a structured AI engineering development process, covering requirements analysis, data preparation, pipeline development, data-quality assessment, responsible data practices, model selection, controlled evaluation and future system integration.

## 2. Project Objectives

- Provide students with easier access to UTM academic information.
- Reduce the time required to search through lengthy academic documents.
- Organise official academic information into structured and searchable data.
- Develop a reliable document-based academic information assistant.
- Ensure data quality, source traceability and responsible data handling.
- Provide answers supported by relevant document and page references.
- Evaluate suitable language models using controlled experiments.
- Minimise unsupported answers and inappropriate information disclosure.

## 3. Data Sources

The project currently uses three official UTM academic documents:

| Source ID | Document | Original Records | Cleaned Records |
|---|---|---:|---:|
| S01 | Academic Regulations 2026 | 251 | 232 |
| S02 | Course Registration Guide 2026/2027 | 17 | 13 |
| S03 | Academic Calendar 2026/2027 | 17 | 17 |
| **Total** | | **285** | **262** |

These documents provide the foundation for UniGuide's future document-based question-answering system.

Document reuse permissions, source currency and identified data-quality concerns remain subject to verification.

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
│   └── week5_model_selection_decision_record.pdf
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
│   └── week5_category_comparison.png
│
├── notebooks/
│   ├── Week 3 pipeline notebook
│   ├── week4_quality.ipynb
│   └── week5_model_selection.ipynb
│
├── prompts/
├── src/
└── README.md
```

Note: This structure represents the intended project organisation. Previous supporting artefacts must be restored where missing. Restricted source documents and datasets are maintained locally unless redistribution is authorised.

## 6. Data Processing Pipeline — Week 3

The UniGuide data pipeline prepares academic documents through the following stages:

1. **Data Collection:** Collect selected official UTM academic PDF documents.
2. **Text Extraction:** Extract document text using PDF processing libraries.
3. **OCR Fallback:** Apply OCR when normal text extraction is insufficient.
4. **Text Cleaning:** Clean and organise the extracted text.
5. **Chunking:** Divide extracted content into smaller sections using paragraph-aware chunking.
6. **Validation:** Verify prepared outputs and their structural consistency.
7. **Provenance Tracking:** Record source fingerprints, output fingerprints and source-to-output mappings.

The pipeline produces structured JSONL records containing document text, source IDs, page references and record identifiers.

A total of 285 prepared records were generated for subsequent data-quality assessment.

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

**Full Week 4 Report:** [Data Quality and Bias Report](docs/week4_data_quality_report.md)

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

Three language models were examined through documentary evidence and engineering comparison.

| Candidate | Model | Access Path | Test Status |
|---|---|---|---|
| A | Qwen2.5-1.5B-Instruct | Hugging Face Transformers | Tested |
| B | SmolLM2-1.7B-Instruct | Hugging Face Transformers | Tested |
| C | GPT-6.1 Terra | Hosted OpenAI API | Not Tested |

Official model references:

- [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct)
- [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)

Candidates A and B were verified as available open-weight models under the Apache 2.0 licence.

Candidate C was retained as a hosted alternative but was not executed because authorised API access was not established.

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

The evaluation specification is available at [week5_private_eval.json](evaluation/week5_private_eval.json).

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

The detailed evaluation findings are available in:

- [Evaluation Results](evaluation/week5_evaluation_results.csv)
- [Manual Scoring Review](evaluation/week5_scoring_review.csv)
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

The evaluation was conducted using CPU-based inference because GPU acceleration was unavailable. Therefore, the latency measurements should not be interpreted as representative of future GPU-based deployment performance.

### 8.10 Model Selection Decision

**Decision: HOLD**

| Acceptance Criterion | Required Threshold | Qwen2.5 | SmolLM2 |
|---|---:|---|---|
| Task Success Rate | At least 80% | FAIL — 60% | FAIL — 40% |
| P90 Inference Latency | At most 10 seconds | FAIL — 61.529 s | FAIL — 39.671 s |

Neither model satisfied the mandatory quality and latency requirements.

Qwen2.5-1.5B-Instruct is retained as the preferred candidate for further investigation because it demonstrated higher task quality and stronger citation behaviour.

However, the model is not considered accepted for deployment or validated integration.

Future investigations will focus on prompt engineering, citation validation, policy reasoning, conflicting-evidence handling and GPU-based inference.

Fine-tuning is deferred until simpler interventions have been evaluated.

### 8.11 Week 5 Report

- [Model Selection Decision Record — Markdown](docs/week5_model_selection_decision_record.md)
- [Model Selection Decision Record — PDF](docs/week5_model_selection_decision_record.pdf)
- [Week 5 Model Selection Notebook](notebooks/week5_model_selection.ipynb)

## 9. Current Project Progress

| Component | Status |
|---|---|
| Project setup and source identification | Completed |
| Week 2 requirements analysis | Completed |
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
| Source currency and reuse permissions | Pending verification |
| Verification of quarantined records | Pending |
| Prompt engineering and guardrails | Planned for Week 6 |
| Embedding and retrieval development | Not Started |
| RAG system implementation | Not Started |
| Formal system evaluation | Not Started |

## 10. Project Outputs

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

Restricted outputs are maintained locally unless sharing is authorised.

## 11. How to Run the Project

### Week 3 — Data Preparation

1. Open the Week 3 pipeline notebook in Google Colab.
2. Upload the required academic PDF documents.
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

**Important:** If the Week 5 evaluation outputs have already been saved, restore the existing project backup and load the evaluation results directly. There is no need to repeat model inference unless conducting a new controlled experiment.

## 12. Data and Access Considerations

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

## 13. Future Development

### Week 6 — Prompt Engineering and Model Behaviour

- Improve instructions for evidence-grounded academic question answering.
- Implement structured source citation requirements.
- Improve policy and conditional reasoning.
- Handle missing and conflicting academic information.
- Strengthen privacy and out-of-scope guardrails.
- Conduct controlled comparisons against the Week 5 baseline.
- Re-evaluate model quality and latency.
- Investigate GPU-based inference where available.
- Reassess the model acceptance decision.

### Week 7 — Retrieval-Augmented Generation

- Generate document embeddings from the permitted knowledge corpus.
- Implement semantic search and vector indexing.
- Develop document retrieval functionality.
- Integrate retrieved academic evidence with a suitable language model.
- Preserve source metadata for answer citations.
- Evaluate retrieval relevance and document coverage.

### Week 8 — Formal System Evaluation

- Evaluate end-to-end academic question-answering accuracy.
- Measure citation correctness and retrieval performance.
- Assess response latency and query-handling reliability.
- Evaluate insufficient-information and out-of-scope behaviour.
- Assess responsible AI controls and remaining limitations.
- Refine the system based on evaluation results.

### Longer-Term Development

- Resolve outstanding data-quality and permission issues.
- Expand academic document and programme coverage.
- Improve extraction quality for complex PDF layouts.
- Develop a user-friendly interface for UTM students.
- Perform further validation before public deployment.

---

**Project Name:** UniGuide – UTM Academic Information Assistant

**Institution:** Universiti Teknologi Malaysia (UTM)

**Course:** AI Engineering

**Current Development Stage:** Week 5 — Model Selection and Controlled Private Evaluation

**Week 4 Data Quality-Gate Decision:** GO WITH CONDITIONS

**Week 5 Model Acceptance Decision:** HOLD

**Preferred Model for Further Investigation:** Qwen2.5-1.5B-Instruct
