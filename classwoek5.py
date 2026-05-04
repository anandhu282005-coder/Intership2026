class MLModel:
    def __init__(self):
        self.is_trained = False

    def train(self):
        self.is_trained = True
        print("Model Trained Successfully")

    def predict(self):
        if self.is_trained:
            print("Prediction: Success")
        else:
            print("Error: Please train the model first")


# Creating object
model = MLModel()

# Trying prediction before training
model.predict()

# Training the model
model.train()

# Prediction after training
model.predict()