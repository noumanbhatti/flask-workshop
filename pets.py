from flask import Flask, render_template, request

app = Flask(__name__)

# Sample JSON data with image URLs
pets = [
    {"id": 1, "name": "Bella", "type": "Dog", "age": 3, "price": 500,
     "image": "dog.png"},
    {"id": 2, "name": "Milo", "type": "Cat", "age": 2, "price": 300,
     "image": "cat.png"},
    {"id": 3, "name": "Charlie", "type": "Parrot", "age": 1, "price": 150,
     "image": "parrot.png"},
    {"id": 4, "name": "Luna", "type": "Rabbit", "age": 1, "price": 120,
     "image": "rabbit.png"},
    {"id": 5, "name": "Max", "type": "Dog", "age": 4, "price": 600,
     "image": "puppy.png"}
]


@app.route("/")
def home():
    return render_template("pets.html", pets=pets)

@app.route("/buy/<int:pet_id>", methods=["POST"])
def buy(pet_id):
    pet = next((p for p in pets if p["id"] == pet_id), None)
    if pet:
        return render_template("thankyou-pets.html", pet=pet)
    return "Pet not found", 404

if __name__ == "__main__":
    app.run(debug=True)
