# import os
# import google.generativeai as genai

# genai.configure(api_key="AIzaSyAhC61FbXmoq-rdgIK8H5kyoHgpbjyT-TM")
# model = genai.GenerativeModel("gemini-1.5-flash")
# media = os.path.dirname(os.path.abspath(__file__)) + "/"
# sample_pdfs = [genai.upload_file(media + f"/file_{i}.pdf") for i in range(1, 4)]
# responses = [model.generate_content(["rekomendasikan saya orang yang bisa saya rekrut mrnjadi AI enginer dari file berikut dan sekripsikan nama, skil, pengalaman, pendidikan, alamat, email, no hp, tanggal lahir, tempat lahir, jenis kelamin, agama, status, kewarganegaraan, hobi, organisasi, sertifikat, penghargaan, referensi, tujuan, kelebihan, kekurangan, target, motivasi, pengalaman organisasi, pengalaman kerja, pengalaman magang, pengalaman proyek, pengalaman penelitian, pengalaman lomba. buat outputnya menjadi json. catatan jika tidak dapat merekomendasikan urutkan persentase tertinggi yang kemungkinan bisa saya rekrut", pdf]) for pdf in sample_pdfs]
# for response in responses:
#     print(response.text)

import os
import google.generativeai as genai

def configure_genai(api_key: str, model_name: str):
    """
    Konfigurasi API Generative AI.
    """
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(model_name)

def upload_pdfs(directory: str, file_prefix: str, file_count: int):
    """
    Unggah file PDF dari direktori tertentu.
    """
    pdf_paths = [os.path.join(directory, f"{file_prefix}_{i}.pdf") for i in range(1, file_count + 1)]
    uploaded_files = [genai.upload_file(pdf_path) for pdf_path in pdf_paths]
    return uploaded_files

def generate_recommendations(model, uploaded_pdfs):
    """
    Hasilkan rekomendasi kandidat dari file PDF yang diunggah.
    """
    recommendations = []
    prompt_template = (
        "Dari file berikut, rekomendasikan kandidat terbaik untuk menjadi AI engineer. Sertakan dalam format JSON: "
        "nama, skil utama, pengalaman kerja utama, pendidikan terakhir, dan persentase kecocokan. "
        "Berikan maksimal 3 kandidat terbaik atau beri tahu jika tidak ditemukan kandidat yang sesuai."
    )
    
    for pdf in uploaded_pdfs:
        response = model.generate_content([prompt_template, pdf])
        recommendations.append(response.text)
    
    return recommendations

def main():
    # Konfigurasi
    API_KEY = "AIzaSyAhC61FbXmoq-rdgIK8H5kyoHgpbjyT-TM"
    MODEL_NAME = "gemini-1.5-flash"
    DIRECTORY = os.path.dirname(os.path.abspath(__file__))
    FILE_PREFIX = "file"
    FILE_COUNT = 3

    # Inisialisasi model
    model = configure_genai(API_KEY, MODEL_NAME)
    
    # Unggah file PDF
    uploaded_pdfs = upload_pdfs(DIRECTORY, FILE_PREFIX, FILE_COUNT)
    
    # Hasilkan rekomendasi
    recommendations = generate_recommendations(model, uploaded_pdfs)
    
    # Tampilkan hasil
    for idx, recommendation in enumerate(recommendations, start=1):
        print(f"Recommendation for File {idx}:\n{recommendation}\n")

if __name__ == "__main__":
    main()
