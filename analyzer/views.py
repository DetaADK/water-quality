from django.shortcuts import render
from .fuzzy_engine import predict_water_quality
from .evaluation import evaluate_dataset
from django.core.paginator import Paginator


def index(request):
    result = None
    error = None

    # Nilai awal form
    input_values = {
        "ph": "",
        "turbidity": "",
        "solids": "",
    }

    # Jika pengguna mengirim form
    if request.method == "POST":

        # Ambil input dari form
        input_values = {
            "ph": request.POST.get("ph", ""),
            "turbidity": request.POST.get("turbidity", ""),
            "solids": request.POST.get("solids", ""),
        }

        try:
            # Konversi input menjadi angka
            ph = float(input_values["ph"])
            turbidity = float(input_values["turbidity"])
            solids = float(input_values["solids"])

            # Validasi rentang input
            if not 0 <= ph <= 14:
                raise ValueError("pH harus berada antara 0 sampai 14.")

            if not 0 <= turbidity <= 7:
                raise ValueError("Turbidity harus berada antara 0 sampai 7.")

            if not 0 <= solids <= 65000:
                raise ValueError("Solids harus berada antara 0 sampai 65000.")

            # Panggil fuzzy engine
            result = predict_water_quality(
                ph,
                turbidity,
                solids
            )

        except ValueError as e:
            error = str(e)

        except Exception as e:
            error = f"Terjadi kesalahan pada sistem: {e}"

    # Kirim data ke template
    context = {
        "result": result,
        "error": error,
        "input_values": input_values,
    }

    return render(request, "analyzer/index.html", context)

def evaluation_view(request):

    # Menjalankan evaluasi dataset
    evaluation = evaluate_dataset()

    # Mengambil seluruh hasil prediksi
    results = evaluation["results"]

    # Mengubah DataFrame menjadi list dictionary
    results = results.to_dict(orient="records")


    # ==========================================
    # FILTER DATA
    # ==========================================

    status_filter = request.GET.get("status", "all")

    if status_filter == "correct":

        results = [
            row for row in results
            if row["Correct"] == True
        ]

    elif status_filter == "incorrect":

        results = [
            row for row in results
            if row["Correct"] == False
        ]


    # ==========================================
    # PAGINATION
    # ==========================================

    paginator = Paginator(results, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)


    # ==========================================
    # CONTEXT
    # ==========================================

    context = {

        "evaluation": evaluation,

        "page_obj": page_obj,

        "status_filter": status_filter,

        "total_filtered": len(results),

    }


    return render(
        request,
        "analyzer/evaluation.html",
        context
    )