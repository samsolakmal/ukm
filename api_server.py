from flask import Flask, jsonify, request

app = Flask(__name__)

# 🔹 DATA (bisa kamu ganti nanti)
data_kampus = {
    "jadwal": "Senin - Jumat jam 08:00 WIB",
    "prodi": ["Ilmu Komunikasi", "PGSD", "Pendidikan Bahasa Inggris"],
    "fasilitas": ["WiFi", "Lab Komputer", "Perpustakaan"],
    "lokasi": "Banda Aceh"
}

# 🔥 1. API utama kampus
@app.route("/api/kampus")
def kampus():
    return jsonify(data_kampus)

# 🔥 2. API khusus jadwal
@app.route("/api/jadwal")
def jadwal():
    return jsonify({"jadwal": data_kampus["jadwal"]})

# 🔥 3. API khusus prodi
@app.route("/api/prodi")
def prodi():
    return jsonify({"prodi": data_kampus["prodi"]})

# 🔥 4. API fasilitas
@app.route("/api/fasilitas")
def fasilitas():
    return jsonify({"fasilitas": data_kampus["fasilitas"]})

# 🔥 5. API search sederhana (AI ringan)
@app.route("/api/search")
def search():
    q = request.args.get("q", "").lower()

    if "jadwal" in q:
        return jsonify({"hasil": data_kampus["jadwal"]})
    elif "prodi" in q:
        return jsonify({"hasil": ", ".join(data_kampus["prodi"])})
    elif "fasilitas" in q:
        return jsonify({"hasil": ", ".join(data_kampus["fasilitas"])})
    elif "lokasi" in q:
        return jsonify({"hasil": data_kampus["lokasi"]})
    else:
        return jsonify({"hasil": "Data tidak ditemukan"})

# 🔥 RUN SERVER (WAJIB pakai ini biar bisa akses IP)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)