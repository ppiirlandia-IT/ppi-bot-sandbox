# ppi-bot-sandbox

A sandbox repository for testing the PPI Irlandia IT team's Builder and Reviewer
workflow (feature branch, pull request, review). Nothing here is deployed to
production.

## Hello page

`index.html` is a single static page that says "Hello from PPI Irlandia".

- **No build step and no dependencies.** It is plain HTML with inline CSS.
- **No scripts, cookies, analytics or external files.** A Content-Security-Policy
  in the page blocks anything that is not inline CSS.
- **No personal data.** See [`docs/data-map.md`](docs/data-map.md).

### Run it locally

Open `index.html` in a browser, or serve the folder:

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

### Test it

The tests use only the Python standard library (Python 3.8 or newer):

```sh
python3 -m unittest discover -s tests -v
```

### Deploy

Not deployed. If this page is ever published (for example with GitHub Pages), a
human maintainer must approve it first and turn on "Enforce HTTPS" (SEC-12).

### Configuration

No environment variables are needed. `.env.example` is kept as the template for
any future settings; never commit a real `.env` file.
