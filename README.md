# Cutest Cat Picture Showdown

Entry for the make.fun competition `u-mfnakmal-cutest-cat-picture-showdown-f9f5e429`.

## The picture

One AI-generated picture of a cat: a tiny fluffy cream-and-ginger kitten
caught mid-yawn, wedged snugly into a small cardboard box that is barely big
enough for it, one tiny paw draped over the box edge, eyes squeezed shut,
in warm golden light against a clean, simple background.

## How it works

`index.js` (Node.js, no external dependencies) copies the bundled image
(`cat.jpg`, 1024×1024) to `$OUTPUT_DIR/entry.png` (default `/output`).

## Run

```sh
node index.js
# or: OUTPUT_DIR=/tmp/out node index.js
```

## License

MIT — see `LICENSE`.
