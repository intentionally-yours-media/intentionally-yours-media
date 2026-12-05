# Batch 2 build tools

How batch 2 (Dec 16-31, 2026) was made. Run them from a working copy at /home/claude/build that also has `npm i @fontsource/italiana @fontsource/montserrat @fontsource/fredoka playwright`:

1. `python3 slides.py`: writes every frame as HTML (brand fonts Italiana + Montserrat, Fredoka for the kids line).
2. `node render.js [id-prefix ...]`: screenshots frames to out/frames.
3. `python3 video.py [S10 R4 ...]`: beat-synced stories (pop in 0.45 s, punch at the drop, pulse per beat) and reels (cuts on the beat) using music/.
4. `python3 manifest.py`: captions, first comments (hashtags), links and times. Output is 2026-batch2/posts.json.

Kids product photos come straight from the Shopify CDN (cdn.shopify.com), which this build environment can't download, so kids carousels pair a designed cover with those URLs and kids stories are image stories.
