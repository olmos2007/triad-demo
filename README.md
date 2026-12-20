# TRIAD · Городская безопасность в Узбекистане

**[Открыть демо](https://olmos2007.github.io/triad-demo/?lang=ru)**　·　[O‘zbekcha](https://olmos2007.github.io/triad-demo/?lang=uz)　·　[English](https://olmos2007.github.io/triad-demo/?lang=en)

Житель находится в 860 метрах от аварии. Радиус оповещения — 800 метров, а телефон может ошибиться на 100. **Стоит ли показать предупреждение?** В TRIAD можно изменить одно условие и увидеть, когда меняется ответ.

**[Скачать демо (ZIP)](https://github.com/olmos2007/triad-demo/archive/refs/heads/main.zip)** · [Как проверяли результаты](EVALUATION.md) · [Проверить расчёты](verify.py)

Демо работает в браузере без регистрации и доступа к геолокации. Для показа без интернета распакуйте ZIP и откройте `index.html`.

[![Симуляция аварии на водопроводе. Погрешность координат пересекает границу зоны оповещения.](alert.jpg)](https://olmos2007.github.io/triad-demo/?lang=ru#map)

## Три эксперимента за минуту

| Задача | Что изменить | Что заметить |
| --- | --- | --- |
| [Оповестить жителя](https://olmos2007.github.io/triad-demo/?lang=ru#map) | Выберите «У границы». Снизьте погрешность со 100 до 50 м. Затем расширьте зону на весь город и отмените сигнал. | При 100 м житель может быть внутри зоны. При 50 м ближайшая возможная точка уже за границей. Общегородской сигнал действует везде до отмены. |
| [Проверить банковское SMS](https://olmos2007.github.io/triad-demo/?lang=ru#sms) | Сравните «Акция» и «Сайт банка». Текст одинаковый, адреса разные. | Банк подтвердил акцию, но указал только одну страницу. Для другой ссылки данных недостаточно. В третьем примере банк прямо опроверг запрос. |
| [Оценить поток обращений](https://olmos2007.github.io/triad-demo/?lang=ru#forecast) | Уменьшите порог передачи аналитику с 65% до 40% и откройте фактический результат. | Вероятность всплеска остаётся 43,7%. Решение меняется. За следующие полчаса пришло ноль сообщений, поэтому дополнительная проверка оказалась бы лишней. |

Снимки экрана　·　[Оповещения](alert.jpg)　·　[SMS tahlili](sms.jpg)　·　[Forecast](forecast.jpg)

## Что уже измерено

- **Прогноз на 30 минут.** На 16 259 синтетических срезах смесь двух моделей снизила ошибку вероятности Brier с 0,184619 до 0,181251 относительно лучшего из четырёх базовых методов. При пороге 65% она обнаружила ещё 37 всплесков и дала ещё 53 ложных срабатывания.
- **Границы оповещения.** На 12 000 тестовых точек при ошибке в заявленных пределах учёт погрешности снизил пропуски с 470 до 0. Лишних показов стало 1 978 вместо 426. Когда ошибка могла вдвое превысить заявленную, осталось 204 пропуска.

**Статус проекта — исследовательский прототип.** Карта и порог пересчитываются в браузере. Прогноз и выводы по адресам взяты из записанного тестового прогона TRIAD. Данные синтетические, банки вымышлены, реальные уведомления не отправляются. Следующий шаг — пилот с обезличенными данными и оценкой нагрузки на операторов.

<details>
<summary><strong>O‘zbekcha · Bir daqiqalik sinov</strong></summary>

[Demoni ochish](https://olmos2007.github.io/triad-demo/?lang=uz) · TRIAD shahar xavfsizligi bo‘yicha uch qarorni tushuntiradi. [ZIP arxivini yuklab oling](https://github.com/olmos2007/triad-demo/archive/refs/heads/main.zip), arxivdan `index.html` faylini chiqarib, brauzerda oching va **UZ** ni tanlang.

1. **Xabarlar** bo‘limida «Chegarada» ni tanlang. Joylashuv xatoligini 100 metrdan 50 metrgacha kamaytiring.
2. **SMS tahlili** bo‘limida bir xil taklifdagi ikki manzilni solishtiring. Bank faqat bitta sahifani tasdiqlagan.
3. **Prognoz** bo‘limida tekshiruv chegarasini 40% gacha tushiring. Keyingi yarim soat natijasini oching.

Sinovda sun’iy ma’lumotlar ishlatilgan. Demo joylashuvingizni so‘ramaydi va haqiqiy ogohlantirish yubormaydi.
</details>

<details>
<summary><strong>English · One-minute walkthrough</strong></summary>

[Launch demo](https://olmos2007.github.io/triad-demo/?lang=en) · TRIAD is a public safety research prototype for Uzbekistan. [Download the ZIP](https://github.com/olmos2007/triad-demo/archive/refs/heads/main.zip), extract it, open `index.html` in a browser and select **EN**.

1. Under **Alerts**, select **Near edge**. Reduce location uncertainty from 100 to 50 metres, then issue and cancel a simulated citywide alert.
2. Under **SMS check**, compare two identical offers with different addresses. Only one exact page appears in the bank’s notice.
3. Under **Forecast**, lower the review threshold to 40% and reveal the next half hour. The forecast stays the same while the review decision changes.

All examples are synthetic. The demo requests no location access and sends no alerts. See the [evaluation notes](EVALUATION.md) for assumptions, error counts and limitations.
</details>
