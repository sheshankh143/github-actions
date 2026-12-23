project = "TelcoGuard"
model = "RandomForest"
accuracy = 0.87

with open("result.txt", "w") as file:
    file.write(f"Project: {project}\n")
    file.write(f"Model: {model}\n")
    file.write(f"Accuracy: {accuracy}\n")

print("File generated successfully")