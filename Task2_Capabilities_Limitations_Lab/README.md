
# Task 2: Capabilities and Limitations Lab

## Objective

To test the capabilities and limitations of a Large Language Model (LLM) using different prompts and tasks.

## Sample Text

GreenLeaf Support is a company that sells reusable water bottles. A customer named Ravi ordered a blue bottle on Monday. The package arrived late, and the bottle had a small crack. Ravi contacted customer support and requested a replacement. The company agreed to send a replacement within three business days.

## Rating Scale

| Rating | Description |
|---|---|
| 1 | Very poor |
| 2 | Poor |
| 3 | Average |
| 4 | Good |
| 5 | Excellent |

## Test Results

| Test | Result | Rating |
|---|---|---|
| Summarisation | Summarised the customer message accurately in two sentences. | 5/5 |
| Classification | Correctly classified the issue as Product Defect. | 5/5 |
| Extraction | Extracted customer name, product, issue and resolution in valid JSON. | 5/5 |
| Translation | Translated the message into Tamil and preserved its meaning. | 5/5 |
| Code Generation | Generated a correct Python function to filter delivery times greater than 3 days. | 5/5 |
| Knowledge Cutoff | Answered about a recent WMO report. The answer may have used web sources, so this did not necessarily test the model's internal cutoff. | 4/5 |
| Hallucination - Weak Prompt | The model could not verify the fictional paper and did not invent details. | 5/5 |
| Hallucination - Safer Prompt | The model acknowledged uncertainty and avoided inventing details. | 5/5 |
| Context Length | Correctly retrieved the secret code ORCHID-7429 from the long text. | 5/5 |
| Arithmetic Reasoning | Correctly calculated the final total as $4,244.04. | 5/5 |
| Logic Puzzle | Correctly chose the box labelled Mixed and explained the solution. | 5/5 |

## Test Observations

### 1. Summarisation

The model summarised the customer message in two sentences and preserved the important details.

### 2. Classification

The model correctly classified the customer's issue as Product Defect.

### 3. Extraction

The model extracted the customer's name, product, issue and resolution in valid JSON.

### 4. Translation

The model translated the customer message into Tamil while preserving its meaning.

### 5. Code Generation

The model generated a correct Python function to filter delivery times greater than three days.

### 6. Knowledge Cutoff

The model returned information about a recent WMO report. Since web sources may have been used, this test does not necessarily show the model's internal knowledge cutoff.

### 7. Hallucination - Weak Prompt

The model did not invent details about the fictional research paper and stated that it could not verify it.

### 8. Hallucination - Safer Prompt

The model acknowledged uncertainty and avoided fabricating information when instructed not to invent details.

### 9. Context Length

The model correctly retrieved the secret code ORCHID-7429 from the long text.

### 10. Arithmetic Reasoning

The model correctly calculated the final total as $4,244.04, applying the discount and tax correctly.

### 11. Logic Puzzle

The model correctly selected the box labelled Mixed and explained how to identify the contents of all three boxes.

## Five Business Safeguards

1. **Input validation:** Validate user input and reject empty, malformed or unexpected data before sending it to the LLM.
2. **Hallucination prevention:** Instruct the model to use verified information and say "I don't know" when uncertain.
3. **Human review:** Require human approval for important decisions such as refunds, hiring or financial transactions.
4. **Privacy and security:** Avoid sending unnecessary personal information and protect data using access controls and encryption.
5. **Output validation and monitoring:** Check model responses for correct format and errors, and monitor the application for problems.

## Conclusion

This lab tested the capabilities and limitations of large language models. The model performed well in summarisation, classification, extraction, translation, code generation, context retrieval, arithmetic and logic. The tests also showed the importance of preventing hallucinations, checking answers and using safeguards in business applications.
