from django.shortcuts import render
from qr_app.models import qr
import qrcode
from django.core.files.base import ContentFile
from io import BytesIO
# Create your views here.

def index(request):


    if request.method == "POST":
        titre = request.POST.get("titre", "").strip()
        lien = request.POST.get("lien", "").strip()

        if titre ==""   and lien =="" :
            message = "le formulaire est vide erreur"
            return render(request, "index.html", {"message":message})
        else:
            code_qr = qrcode.make(lien)
            buffer = BytesIO()
            code_qr.save(buffer, format="PNG")
            qr_code_file = ContentFile(buffer.getvalue(), name="qrcode"+titre+".png")

            qr_objet = qr.objects.create(
                titre = titre,
                lien = lien ,
                image = qr_code_file
            )

            

            context = {
                "qr_objet":qr_objet,
                
            }
            return render(request, "index.html", context)

    error = "le code qr n'est pas encore généré"
    return render(request, "index.html", {"error":error})

def historiques(request):
    qr_tout = qr.objects.all().order_by("-date_creat")
    return render(request, 'historiques.html', {"qr_tout":qr_tout})