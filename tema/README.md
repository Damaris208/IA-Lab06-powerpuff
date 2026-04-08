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

