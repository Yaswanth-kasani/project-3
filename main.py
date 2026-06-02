from flask import Flask, request, jsonify

app = Flask(__name__)
client = MongoClient(
    "mongodb+srv://vu241fa04b20_db_user:YOUR_PASSWORD@cluster0.yn0hbl9.mongodb.net/?appName=Cluster0"
)

db = client["ecommerce_db"]

print("MongoDB Connected")
users = []
products = []
carts = []

@app.route("/")
def home():
    return "E-Commerce API"

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

@app.route("/users", methods=["POST"])
def add_user():

    data = request.get_json()

    user = {
        "id": len(users) + 1,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(user)

    return jsonify({
        "message": "User added",
        "user": user
    })

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/products", methods=["POST"])
def add_product():

    data = request.get_json()

    product = {
        "id": len(products) + 1,
        "name": data["name"],
        "price": data["price"]
    }

    products.append(product)

    return jsonify({
        "message": "Product added",
        "product": product
    })

@app.route("/cart", methods=["GET"])
def get_cart():
    return jsonify(carts)

@app.route("/cart", methods=["POST"])
def add_to_cart():

    data = request.get_json()

    cart_item = {
        "user_id": data["user_id"],
        "product_id": data["product_id"],
        "quantity": data["quantity"]
    }

    carts.append(cart_item)

    return jsonify({
        "message": "Added to cart",
        "cart": cart_item
    })

if __name__ == "__main__":
    app.run(debug=True)