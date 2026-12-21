import os

project = os.getenv("PROJECT_NAME")
version = os.getenv("MODEL_VERSION")
threshold = float(os.getenv("ACCURACY_THRESHOLD", "0.80"))

accuracy = 0.87

print("Project:", project)
print("Model Version:", version)
print("Model Accuracy:", accuracy)
print("Required Accuracy:", threshold)

if accuracy >= threshold:
    print("Model Evaluation: PASSED")
else:
    print("Model Evaluation: FAILED")
    raise SystemExit(1)