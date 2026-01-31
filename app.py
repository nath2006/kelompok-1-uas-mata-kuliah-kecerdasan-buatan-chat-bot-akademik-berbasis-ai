from flask import Flask, render_template, request, jsonify
import pickle
import json
import random

app = Flask(__name__)

with open("model/intent_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("data/academic_data.json", "r", encoding="utf-8") as f:
    academic_data = json.load(f)

def generate_response(intent):
    if intent == "jadwal_krs":
        d = academic_data[intent]
        return f"KRS dibuka pada periode {d['periode']} melalui {d['media']}."

    elif intent == "cara_krs":
        steps = academic_data[intent]["langkah"]
        return "Berikut langkah pengisian KRS:<br>• " + "<br>• ".join(steps)

    elif intent == "syarat_skripsi":
        d = academic_data[intent]
        return f"Mahasiswa dapat mengambil skripsi setelah menempuh minimal {d['min_sks']} SKS dengan IPK minimal {d['min_ipk']}."

    elif intent == "jadwal_ujian":
        d = academic_data[intent]
        return f"UTS dilaksanakan {d['uts']} dan UAS pada {d['uas']}."

    elif intent == "cuti_kuliah":
        d = academic_data[intent]
        return f"Cuti kuliah dapat diajukan maksimal {d['max_semester']} semester melalui {d['pengajuan']}."

    elif intent == "biaya_kuliah":
        d = academic_data[intent]
        return f"Biaya kuliah menggunakan sistem {d['jenis']} dan dibayarkan {d['waktu_bayar']}."

    elif intent == "kontak_baa":
        d = academic_data[intent]
        return f"Email: {d['email']}<br>Telepon: {d['telepon']}"

    elif intent == "salam":
        return random.choice([
            "Halo, Ada yang bisa saya bantu?",
            "Hai! Silakan tanyakan informasi akademik"
        ])

    elif intent == "penutup":
        return "Sama-sama Semoga membantu."

    return "Maaf, saya belum memahami pertanyaan tersebut."

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    intent = model.predict([user_message])[0]
    response = generate_response(intent)

    return jsonify({
        "intent": intent,
        "response": response
    })

if __name__ == "__main__":
    app.run(debug=True)
