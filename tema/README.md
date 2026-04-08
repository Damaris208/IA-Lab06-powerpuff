## Tema A - Evitare cu recuperare

### Descriere comportament

Robotul implementează un comportament de evitare a obstacolelor folosind o mașină de stări cu 3 stări:

* **FORWARD** – robotul se deplasează înainte
* **BACKWARD** – robotul dă înapoi când detectează un obstacol
* **TURNING** – robotul virează pentru a evita obstacolul

Funcționare:

1. Robotul merge înainte până când un senzor frontal detectează un obstacol sub o distanță prag.
2. La detectarea obstacolului, robotul intră în starea **BACKWARD** și se retrage pentru un timp fix.
3. După retragere, robotul intră în starea **TURNING**, unde virează stânga sau dreapta (ales aleator).
4. După viraj, robotul revine în starea **FORWARD** și își continuă deplasarea.

Tranzițiile între stări sunt implementate prin funcția `next_state()`.

---

### Observații

* Robotul nu rămâne blocat în fața obstacolelor deoarece execută automat o manevră de recuperare.
* Alegerea aleatorie a direcției de viraj ajută la evitarea buclelor repetitive.
* Performanța depinde de parametrii aleși (viteze și timpi):

  * dacă timpul de viraj este prea mic, robotul nu schimbă suficient direcția
  * dacă timpul de mers înapoi este prea mic, robotul poate rămâne blocat



  # Tema B - Braitenberg cu înregistrare de date

## Descriere
Acest proiect extinde cerința unui comportament reactiv de evitare a obstacolelor (vehicul Braitenberg tip "Frică"). Prin intermediul scriptului `tema_b_logging.py`, comunicăm cu CoppeliaSim și am adăugat funcționalitatea de a salva într-un fișier `tema_b_log_braitenberg.csv` starea robotului la fiecare iterație (timp, viteze motoare, distanțe senzori 0-7, coordonate X, Y în arenă).

## Generarea rezultatelor și graficele
Scriptul `tema_b_grafice.py` procesează offline logurile CSV extrase și generează automat trei vizualizări (generate cu Matplotlib):
1. **traiectorie.png**: Confirmă vizual parcursul robotului din planul superior (X și Y), evidențiind curbele de evitare.
2. **viteze.png**: Arată clar cum un senzor excitat modifică vitezele celor două motoare pentru a produce virajul reactiv (ex. o roată frânează, alta accelerează).
3. **heatmap_senzori.png**: Arată "zonele calde" – adică timpii specifici în care robotul s-a apropiat periculos de mult de un obstacol și care anume senzor l-a interceptat.

## Observațiile echipei
* [Poți adăuga aici ce ți s-a părut interesant, de ex: "Se observă o corelare perfectă pe grafice între momentul în care heatmap-ul arată o activare pe senzorul S3 și modificarea imediată a vitezelor în graficul 2 pentru a redresa robotul..."]

