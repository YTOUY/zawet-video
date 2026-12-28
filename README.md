# Zawet Video

Собери сценарий и сделай MP4 с подписями.

[Открыть инструмент](https://zawetqq.rest/ai/video/) · [Канал](https://t.me/zawetqq) · [Помощь](https://t.me/zawet_ai/10)

Выбери до 60 изображений из одной папки. Расставь кадры и добавь подписи. Сохрани plan.json рядом с изображениями. Для сборки MP4 запусти команду ниже.

![Видео из скриншотов](preview.png)

## Первый запуск

Понадобятся Python 3.11+ и FFmpeg с libx264 в PATH. Распакуй код, открой терминал в папке проекта. Файл plan.json и снимки положи туда же. До трёх строк на кадр. Поддерживаются 9 × 16, 1 × 1 и 16 × 9, частота 24 кадра/с. Для своего шрифта добавь --font с путём к TTF. Выбери новое имя для каждого ролика.

~~~powershell
python -m pip install -r requirements.txt
python video.py plan.json demo.mp4
~~~

---

## Zawet Video

Plan a captioned slideshow in the browser and render a silent MP4 locally.

[Open the tool](https://zawetqq.rest/ai/video/) · [Support](https://t.me/zawet_ai/10)

Requires Python 3.11+, FFmpeg with libx264 and a TrueType font. Save plan.json from the web editor beside the images. Run the commands above. Output is silent, 24 fps. Use --font for a custom TTF.

The web interface is in Russian. Manrope is included under the [OFL](site/OFL.txt).
