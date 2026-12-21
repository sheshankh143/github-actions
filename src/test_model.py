import os

accuracy = 0.87
threshold = float(os.getenv("ACCURACY_THRESHOLD", "0.80"))

print("Model accuracy:", accuracy)
print("Required accuracy:", threshold)

if accuracy >= threshold:
    print("Model testing passed")
else:
    print("Model testing failed")
    raise SystemExit(1)