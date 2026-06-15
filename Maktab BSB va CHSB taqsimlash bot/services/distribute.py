def taqsimla_maksimal(max_ball: int, qator: int):
    """
    Maksimal ballarni qatorlarga bo'lish
    """
    base = max_ball // qator
    qoldiq = max_ball % qator
    return [(base if i < qator - qoldiq else base + 1) for i in range(qator)]


def taqsimla_olingan(olingan: int, maksimal_qatorlar: list[int]):
    """
    Proporsional taqsimlash:
    - Maksimal qatorlar bilan mos
    - Yig'indi aniq olgan ballga teng
    - Hech qator 0 bo'lmaydi
    - Chapdan to‘g‘ri taqsimlanadi
    """
    qatorlar = len(maksimal_qatorlar)
    total_max = sum(maksimal_qatorlar)

    
    natija = [max(1, round(olingan * m / total_max)) for m in maksimal_qatorlar]

    
    farq = olingan - sum(natija)
    i = 0
    while farq != 0:
        if farq > 0 and natija[i] < maksimal_qatorlar[i]:
            natija[i] += 1
            farq -= 1
        elif farq < 0 and natija[i] > 1:
            natija[i] -= 1
            farq += 1
        i += 1
        if i >= qatorlar:
            i = 0

    return natija

