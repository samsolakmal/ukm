from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/kampus")
def kampus():
    return jsonify({
        "jadwal": "Senin - Jumat jam 08:00 WIB",
        "prodi": ["Ilmu Komunikasi", "PGSD", "Pendidikan Bahasa Inggris"],
        "fasilitas": ["WiFi", "Lab Komputer", "Perpustakaan"],
        "lokasi": "Banda Aceh"
    })

if __name__ == "__main__":
    app.run(debug=True)