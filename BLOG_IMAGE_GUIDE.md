# Blog image standard (Satvik Milk Farm)

Every new blog post needs good images, not just one hero photo.

- **Count:** a hero image plus at least 2 in-article images (process steps, the product, the farm).
- **Source:** real Satvik photos first (cows, farm, jars, delivery). Use illustrations only for recipe steps that cannot be photographed.
- **Size:** max 1200 px wide, under 150 KB each. Never upload raw phone photos or WhatsApp videos.
- **Hero / og:image:** 1200x630 or 1000x1000, set in `og:image` and `twitter:image`.
- **Markup:** `<figure><img src="/assets/img/blog/<slug>-1.jpg" alt="<what is in the photo, with place/product>" width="1200" height="800" loading="lazy" /><figcaption>...</figcaption></figure>`. Hero image: no `loading="lazy"`.
- **Alt text:** describe the photo in plain words, for example "Gir cow being milked at Satvik Milk Farm, Borlai, Valsad". No "image of" and no keyword stuffing.
- **File names:** lowercase with hyphens, for example `gir-cow-milk-vapi-1.jpg`.
- **Schema:** the Article JSON-LD `image` field must match the hero image.
