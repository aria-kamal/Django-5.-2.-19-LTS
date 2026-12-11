from django.http import HttpResponse

def link(request, page):
    preview = f"<h1>{page}</h1>"  # Atau: "<h1>{}</h1>".format(page)
    return HttpResponse(preview)

def index(request):
    return HttpResponse("<h1>Home</h1>")

def angka(request, input):
    heading = "<h1>Page Angka </h1>"
    hasil = heading + str(input)
    return HttpResponse(hasil)

def tanggal(request, tahun, bulan, hari):
    heading2 = "<h1>Page Tanggal</h1>"
    strTahun = f"tahun: {tahun} <br>"
    strBulan = f"bulan: {bulan} <br>"
    strHari = f"hari: {hari} <br>"
    hasilTanggal = heading2 + strTahun + strBulan + strHari
    return HttpResponse(hasilTanggal)