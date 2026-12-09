# Charles Hopson — Personal & Professional Website

### Main Page
- Main hub page linking to the Professional and Personal sections.
- A manually controlled slideshow.
- Light Mode and Dark Mode controls.
  - Light Mode primary color: `#00003f`
  - Dark Mode primary color: `#ffd700`
- Theme preference is saved in the visitor's browser with `localStorage`.

### Professional page
- Education history, including schools, majors, dates, and GPAs as listed on the resume.
- Work experience
- Skills
- A profile-image on the side of the page.
- Clickable email, resume, telephone, and LinkedIn contact links.

### Personal page
- Navigation and search filter feature for various categories of interest
- Favorite Things has a table listing interests in categories
- Biography and Works in Progress have placeholders until a later update

## Run locally

The project pins Node.js `22.12.0` through `mise.toml`. If you use mise:

```bash
mise install
mise exec -- npm install
mise exec -- npm run dev
```

If you manage Node.js another way, use Node.js `22.12.0` or newer in the 22.x line (or another version supported by the installed Vite release), then run:

```bash
npm install
npm run dev
```

Open the local URL printed by Vite, usually `http://localhost:5173`.

## Create a production build

```bash
npm run build
npm run preview
```
