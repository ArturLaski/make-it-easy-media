# make-it-easy-media

Grafiki do postów Make It Easy (Facebook, Instagram) publikowanych przez Metricool.

- `posts/` — gotowe grafiki, nazwa: `RRRR-MM-DD-<slug-artykułu>.jpg`. Metricool pobiera je z `https://raw.githubusercontent.com/ArturLaski/make-it-easy-media/main/posts/<plik>`.
- `template/` — szablon „wariant C”: `make_cover.py` i zdjęcia bazowe `zdjecie-1..5.jpg`.

```
python3 template/make_cover.py --title "Nagłówek" --subtitle "Liczba lub fakt" --photo 1 --out posts/RRRR-MM-DD-slug.jpg
```
