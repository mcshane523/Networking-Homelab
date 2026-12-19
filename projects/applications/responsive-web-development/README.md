[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Infrastructure tooling](../../../docs/project-index.md#infrastructure-tooling)

![Infrastructure tooling — 2 documented cases in this track](../../../assets/portfolio/applications.svg)

# Responsive web development portfolio

| Technical focus | Documented outcome / scope |
|---|---|
| Three responsive HTML/CSS prototypes | Local static demos; no backend |

**Original academic web development prototypes · local demos**

Three static website projects demonstrate increasingly sophisticated semantic HTML and responsive CSS. The fictional brands are not actual operating businesses.

| Demo | Highlights |
|---|---|
| [Aloha Grind](aloha-grind/index.html) | Single-page responsive layout, sections and navigation |
| [EagleShield Cybersecurity](eagleshield/index.html) | Multi-page security-services site, shared styles and labeled contact form |
| [Aloha Plate](aloha-plate/index.html) | Responsive multi-page site, table, keyboard-navigation support and reservation form |

## Run locally
From this directory run `python -m http.server 8000 --bind 127.0.0.1` and open the desired subdirectory in a browser.

## Security and scope
These are frontend prototypes, not secure production services. No authentication, server-side validation, contact delivery, reservations, persistent storage or backend is implemented. Forms use a JavaScript submission guard and an explicit Content Security Policy `form-action 'none'`, plus POST instead of the default GET to avoid URL query exposure. Only fictional placeholder content should be entered. Browser enforcement remains an acceptance check; the source policy is verified by the repository checker. Original academic papers, institutional metadata and unrelated assets are excluded.

## Next acceptance check (proposed)

Check keyboard-only navigation, responsive widths, and browser console errors; attempt a dummy submission with scripts disabled to verify that no form data is transmitted.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: HomeLab Command Center](../homelab-command-center/README.md) · [All cases](../../../docs/project-index.md)
