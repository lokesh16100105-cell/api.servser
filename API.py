from flask import Flask, jsonify, request
import openai

app = Flask(__name__)

openai.api_key = "<your-openai-api-key>"

@app.route('/photo', methods=['GET'])
def generate_photo():
    name = request.args.get('name', '')

    if not name:
        return jsonify({"error": "Please provide a name"}), 400

    response = openai.Image.create(
        prompt=f"A professional portrait photo of a person named {name}",
        n=1,
        size="512x512"
    )

    image_url = response['data'][0]['url']

    return jsonify({
        "name": name,
        "photo": image_url
    })

if __name__ == '__main__':
    app.run(debug=True)
