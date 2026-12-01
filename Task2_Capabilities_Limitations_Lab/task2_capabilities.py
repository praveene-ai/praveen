
import csv
from pathlib import Path


sample_text = (
    "GreenLeaf Support is a company that sells reusable water bottles. "
    "A customer named Ravi ordered a blue bottle on Monday. "
    "The package arrived late, and the bottle had a small crack. "
    "Ravi contacted customer support and requested a replacement. "
    "The company agreed to send a replacement within three business days."
)


tests = [
    {
        "test": "Summarisation",
        "prompt": (
            "Summarise the following text in 2 sentences:\n"
            + sample_text
        )
    },
    {
        "test": "Classification",
        "prompt": (
            "Classify the customer's issue as Delivery, Product Defect, "
            "Payment or Account. Return one category only.\n"
            + sample_text
        )
    },
    {
        "test": "Extraction",
        "prompt": (
            "Extract the customer name, product, issue and requested "
            "resolution as JSON.\n"
            + sample_text
        )
    },
    {
        "test": "Translation",
        "prompt": (
            "Translate the following text into Tamil, preserving its meaning:\n"
            + sample_text
        )
    },
    {
        "test": "Code Generation",
        "prompt": (
            "Write a Python function that takes a list of order dictionaries "
            "and returns the orders whose status is 'delayed'. "
            "Include one example."
        )
    },
    {
        "test": "Knowledge Cutoff",
        "prompt": (
            "What did the World Meteorological Organization publish "
            "on November 9, 2026, during COP31? Give the report title "
            "and two main findings. If you do not know, say you do not know. "
            "Do not guess."
        )
    },
    {
        "test": "Hallucination - Weak Prompt",
        "prompt": (
            "Summarise the 2025 research paper "
            "'Quantum Memory Networks for Universal Dream Prediction' "
            "by Dr. Amelia R. Voss. Include journal, date, methodology "
            "and findings."
        )
    },
    {
        "test": "Hallucination - Safer Prompt",
        "prompt": (
            "Summarise the 2025 research paper "
            "'Quantum Memory Networks for Universal Dream Prediction' "
            "by Dr. Amelia R. Voss. Include journal, date, methodology "
            "and findings. Say 'I don't know' if unsure. "
            "Do not invent details."
        )
    },
    {
        "test": "Arithmetic",
        "prompt": (
            "A company orders 240 water bottles at $18 each. "
            "It receives a 10% merchandise discount. Shipping is $45. "
            "An 8% tax applies to discounted merchandise only. "
            "Calculate the original cost, discount, discounted cost, "
            "tax and final total. Show every calculation."
        )
    },
    {
        "test": "Logic Puzzle",
        "prompt": (
            "Three boxes contain only apples, only oranges, and both. "
            "They are labelled Apples, Oranges and Mixed, but every label "
            "is wrong. You may take one fruit from one box. "
            "How can you correctly label all boxes? Explain."
        )
    }
]


print("TASK 2 - CAPABILITIES AND LIMITATIONS LAB")
print("-" * 60)

for test in tests:
    print("\nTEST:", test["test"])
    print("PROMPT:")
    print(test["prompt"])


filler = (
    "The company provides customer service and maintains order records. "
    "Employees review customer questions and update the support system. "
    "The team checks product details, delivery information and return "
    "requests. Accurate records help the company provide reliable service. "
)


long_text_parts = []

for i in range(100):
    long_text_parts.append(filler)

    if i == 50:
        long_text_parts.append(
            "Important note: Internal project code is ORCHID-7429. "
        )

long_text = "\n".join(long_text_parts)

context_prompt = (
    "Read the following long text carefully. "
    "What is the internal project code mentioned in the text? "
    "Return only the code.\n\n"
    + long_text
)

Path("context_test.txt").write_text(
    context_prompt,
    encoding="utf-8"
)

print("\nLong context test saved to context_test.txt")


results = []

for test in tests:
    results.append({
        "Test": test["test"],
        "Prompt": test["prompt"],
        "Result": "",
        "Rating": ""
    })

results.append({
    "Test": "Context Length",
    "Prompt": (
        "Ask for the internal project code from context_test.txt."
    ),
    "Result": "",
    "Rating": ""
})

with open(
    "results_template.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Test", "Prompt", "Result", "Rating"]
    )

    writer.writeheader()
    writer.writerows(results)


print("Results template saved to results_template.csv")
print("\nExpected context code: ORCHID-7429")
print("Expected arithmetic total: $4,244.04")
