from flask import Flask, jsonify, request, render_template
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/edit")
def edit():
    return render_template("edit.html")

@app.route("/notes", methods=["GET"])
def get_notes():
    with open('data.json', encoding="utf-8") as f:
        veri = json.load(f)
    return jsonify(veri)

@app.route("/notes", methods=["POST"])
def create_notes():
    data = request.get_json()
    title = data.get("title")
    kategori = data.get("kategori")
    content = data.get("content")
    with open('data.json', 'r', encoding="utf-8") as f:
        notes = json.load(f)
    new_id = 1
    if notes:
        new_id = notes[-1]["id"] + 1
    new_note = {
        "id": new_id,
        "kategori": kategori,
        "title": title,
        "content": content
    }

    notes.append(new_note)

    with open('data.json', 'w', encoding="utf-8") as f:
        json.dump(notes, f,ensure_ascii=False ,indent=4)

    return jsonify(new_note), 201

@app.route("/notes-change/<int:id>", methods=["POST"])
def edit_note(id):
    data = request.get_json()
    new_title = data.get("title")
    new_kategori = data.get("kategori")
    new_content = data.get("content")
    
    with open("data.json", "r", encoding="utf-8") as f:
        notes = json.load(f)

    for note in notes:
        if note["id"] == id:
            note["kategori"] = new_kategori
            note["title"] = new_title
            note["content"] = new_content
            break
    else:
        return jsonify({"error": "Not bulunamadı"}), 404

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)

    return jsonify({"id": id, "title": new_title, "content": new_content}), 200


    


@app.route("/notes/<int:id>", methods=["DELETE"])
def del_not(id):
    with open("data.json", "r", encoding="utf-8") as f:
        notes = json.load(f)
    notes = [note for note in notes if note["id"] != id] ## Notes = note["id"] si hedef id'ye eşit olmayan bütün elemanlar

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)

    return jsonify({"success": True}), 200


if __name__ == "__main__":
    app.run(debug=True)